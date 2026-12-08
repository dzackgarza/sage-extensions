#!/usr/bin/env python3
r"""Run one complete #588 kernel incidence row inside an isolated 4 GiB cgroup.

#588's third acceptance clause is that the whole incidence row fits a 4 GiB
runner.  The earlier measurements bounded the *process* ``VmHWM`` at 2560 MiB on
a 16 GiB host; a per-process high-water mark on a larger host is not the runner's
enforced envelope.  This script reproduces the row inside a container whose
memory cgroup is limited to 4 GiB -- the same kind of limit the deployment
runner imposes, and one the kernel enforces with ``memory.max`` rather than
measuring after the fact.

It talks to the host's Docker Engine over ``/var/run/docker.sock`` (the CLI is
not installed in the work container).  The container bind-mounts the runner's
work root at the same path the editable install names, so the measured bytes are
the branch's bytes.  The wrapper records, from inside the container's own
cgroup:

* ``memory.max`` and ``memory.swap.max`` -- the enforced limit;
* ``memory.peak`` -- the aggregate high-water mark of the whole job, including
  every descendant process;
* ``memory.events`` -- ``oom``/``oom_kill`` counters;
* the driver's exit status and its own ``VmHWM`` reading.

``--control`` instead allocates past 4 GiB and must be OOM-killed; it proves the
harness enforces the limit before the row is measured under it.
"""

from __future__ import annotations

import argparse
import http.client
import json
import socket
import sys
import time
import uuid

IMAGE = "ghcr.io/dzackgarza/sage:develop"
WORK_ROOT = "/home/runner/work"
CONTAINER_ROOT = "/__w"
REPOSITORY = "/__w/sage-extensions/sage-extensions"
SOURCE_ROOT = REPOSITORY + "/src"
MEMORY_BYTES = 4 * 1024**3

DRIVER = REPOSITORY + "/results/issue588-kernel-incidence-acceptance.py"

# The image bakes an editable `sage_extensions` whose `.pth` names
# `/repos/sage-extensions/src`, a copy of the repository at image-build time.
# That copy predates the #588 release, so a run that lets the baked `.pth` win
# measures the old source.  `PYTHONPATH` precedes `site-packages` on `sys.path`,
# so it names the branch's bytes; the wrapper then proves the imported module is
# that copy and that it carries the release before the row is measured.
PREFLIGHT = r"""
/sage/.venv/bin/python - <<'PY'
import hashlib

import sage_extensions
from sage_extensions.categories import orthogonal_quotients

module = sage_extensions.__file__
source_path = orthogonal_quotients.__file__
if not module.startswith("/__w/sage-extensions/sage-extensions/src/"):
    raise SystemExit("wrong sage_extensions source: " + module)
with open(source_path) as handle:
    source = handle.read()
if "released instead of holding one group element" not in source:
    raise SystemExit("the measured source lacks the #588 release: " + source_path)
print("sage_extensions=" + module)
print("orthogonal_quotients=" + source_path)
print("source_sha256=" + hashlib.sha256(source.encode()).hexdigest())
PY
"""

WRAPPER = r"""
set -u
export HOME=/tmp/issue588home
mkdir -p "$HOME"
cd {repository}
git config --global --add safe.directory {repository}
echo "git_head=$(git -C {repository} rev-parse HEAD)"
echo "cgroup.memory.max=$(cat /sys/fs/cgroup/memory.max)"
echo "cgroup.memory.swap.max=$(cat /sys/fs/cgroup/memory.swap.max)"
echo "cgroup.memory.peak.before=$(cat /sys/fs/cgroup/memory.peak)"
{preflight}
preflight_status=$?
echo "preflight_status=$preflight_status"
if [ "$preflight_status" -ne 0 ]; then
    echo "the measured source is not the branch's; refusing to run the row"
    exit 90
fi
{command}
status=$?
echo "exit_status=$status"
echo "cgroup.memory.peak.bytes=$(cat /sys/fs/cgroup/memory.peak)"
echo "cgroup.memory.events=$(tr '\n' ' ' < /sys/fs/cgroup/memory.events)"
exit "$status"
"""

CONTROL = r"""
set -u
export HOME=/tmp/issue588home
mkdir -p "$HOME"
echo "cgroup.memory.max=$(cat /sys/fs/cgroup/memory.max)"
/sage/.venv/bin/python - <<'PY'
blocks = []
try:
    while True:
        blocks.append(bytearray(64 * 1024 * 1024))
        print("allocated_mib=%d" % (len(blocks) * 64), flush=True)
except MemoryError:
    print("MemoryError after allocated_mib=%d" % (len(blocks) * 64), flush=True)
    raise SystemExit(3)
PY
status=$?
echo "exit_status=$status"
echo "cgroup.memory.events=$(tr '\n' ' ' < /sys/fs/cgroup/memory.events)"
exit "$status"
"""


class Docker:
    """The host Docker Engine, reached over its Unix socket."""

    def request(self, method: str, path: str, body: dict | None = None):
        connection = http.client.HTTPConnection("localhost")
        connection.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        connection.sock.connect("/var/run/docker.sock")
        payload = None if body is None else json.dumps(body)
        headers = {"Content-Type": "application/json"} if body is not None else {}
        connection.request(method, path, body=payload, headers=headers)
        response = connection.getresponse()
        data = response.read()
        connection.close()
        if response.status >= 400:
            raise RuntimeError(f"{method} {path}: {response.status} {data[:800]!r}")
        return data


def container_body(command: str) -> dict:
    environment = [
        "HOME=/tmp/issue588home",
        "PATH=/opt/elan/bin:/sage/.venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
        "DEBIAN_FRONTEND=noninteractive",
        "GIT_CEILING_DIRECTORIES=/sage/subprojects",
        "SAGE_BIN=/sage/.venv/bin/sage",
        "ELAN_HOME=/opt/elan",
        "JULIA_DEPOT_PATH=/opt/julia-depot:",
        "JULIA_CPU_TARGET=generic",
        "JULIA_BINDIR=/opt/julia/bin",
        "PYTHON_JULIAPKG_EXE=/opt/julia/bin/julia",
        "PKG_CONFIG_PATH=/sage/.venv/lib/pkgconfig",
        "NORMALIZ_LOCAL_DIR=/sage/.venv",
        f"PYTHONPATH={SOURCE_ROOT}",
    ]
    return {
        "Image": IMAGE,
        "Entrypoint": ["bash", "-lc"],
        "Cmd": [command],
        "WorkingDir": REPOSITORY,
        "Env": environment,
        "Tty": True,
        "HostConfig": {
            "Binds": [f"{WORK_ROOT}:{CONTAINER_ROOT}"],
            "Memory": MEMORY_BYTES,
            "MemorySwap": MEMORY_BYTES,
            "NetworkMode": "none",
            "CgroupnsMode": "private",
            "AutoRemove": False,
            "ShmSize": 256 * 1024 * 1024,
        },
    }


def run(command: str, label: str) -> int:
    engine = Docker()
    name = f"issue588-{label}-{uuid.uuid4().hex[:8]}"
    created = json.loads(
        engine.request(
            "POST", f"/containers/create?name={name}", container_body(command)
        )
    )
    container = created["Id"]
    try:
        engine.request("POST", f"/containers/{container}/start")
        started = time.monotonic()
        waited = json.loads(engine.request("POST", f"/containers/{container}/wait"))
        elapsed = time.monotonic() - started
        logs = engine.request("GET", f"/containers/{container}/logs?stdout=1&stderr=1")
        sys.stdout.write(logs.decode("utf-8", "replace"))
        print(f"# wall_seconds={elapsed:.1f}")
        return int(waited["StatusCode"])
    finally:
        engine.request("DELETE", f"/containers/{container}?force=1")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--group", choices=("Otilde", "Otilde+"), help="kernel row to certify"
    )
    parser.add_argument(
        "--control",
        action="store_true",
        help="allocate past 4 GiB; the OOM kill proves the limit",
    )
    arguments = parser.parse_args(argv)
    if arguments.control:
        print(
            f"# control: allocating past {MEMORY_BYTES // 1024**3} GiB under memory.max; an OOM kill is the pass"
        )
        return run(CONTROL, "control")
    if not arguments.group:
        parser.error("--group is required unless --control is given")
    command = WRAPPER.format(
        repository=REPOSITORY,
        preflight=PREFLIGHT,
        command=f"/sage/.venv/bin/python {DRIVER} --group {arguments.group} --cap 5400",
    )
    print(
        f"# {arguments.group}: complete row under memory.max={MEMORY_BYTES} bytes, swap.max=0"
    )
    return run(command, arguments.group.lower().replace("+", "plus"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
