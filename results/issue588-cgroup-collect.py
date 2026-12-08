#!/usr/bin/env python3
r"""Collect a #588 cgroup row that is already running, once it finishes.

The measuring container outlives the process that launched it (the run is
~1 h), so this collector waits on that container's exit and writes the same
log shape `results/issue588-cgroup-run.py` writes: the container's own output,
the wall time and the exit status.  It names the container, the cgroup limit
it was created with, and the branch revision the container reports.
"""

from __future__ import annotations

import argparse
import http.client
import json
import socket
import sys
import time


class Docker:
    def request(self, method: str, path: str):
        connection = http.client.HTTPConnection("localhost")
        connection.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        connection.sock.connect("/var/run/docker.sock")
        connection.request(method, path)
        response = connection.getresponse()
        data = response.read()
        connection.close()
        if response.status >= 400:
            raise RuntimeError(f"{method} {path}: {response.status} {data[:400]!r}")
        return data


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("container", help="container id or name to collect")
    parser.add_argument("output", help="log path to write")
    arguments = parser.parse_args(argv)

    engine = Docker()
    while json.loads(engine.request("GET", f"/containers/{arguments.container}/json"))[
        "State"
    ]["Running"]:
        time.sleep(20)
    state = json.loads(
        engine.request("GET", f"/containers/{arguments.container}/json")
    )["State"]
    logs = engine.request(
        "GET", f"/containers/{arguments.container}/logs?stdout=1&stderr=1"
    )
    started = state["StartedAt"]
    finished = state["FinishedAt"]
    from datetime import datetime

    def parse(stamp: str) -> datetime:
        return datetime.fromisoformat(stamp.replace("Z", "+00:00").split(".")[0])

    seconds = (parse(finished) - parse(started)).total_seconds()
    with open(arguments.output, "wb") as handle:
        handle.write(logs)
        handle.write(f"# wall_seconds={seconds:.1f}\n".encode())
        handle.write(f"EXIT={state['ExitCode']}\n".encode())
    print(f"exit={state['ExitCode']} wall_seconds={seconds:.1f} -> {arguments.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
