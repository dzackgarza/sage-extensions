# #588: the full incidence rows under an enforced 4 GiB runner bound

The 2026-12-08 specification re-audit (`SE-588-PERF-01`) accepted the full-row
measurements but drew the boundary correctly: the driver bounds its *own*
`VmHWM` at 2560 MiB, and a per-process high-water mark on a 16 GiB host is not
the deployment runner's enforced envelope. The third acceptance clause of #588
is that the whole incidence row **fits a 4 GiB runner**, so the row has to be
executed under that limit, not beside it.

This record executes each complete row inside a container whose memory cgroup is
limited to 4 GiB. The kernel enforces `memory.max`; the run cannot silently
exceed it. `memory.peak` is the aggregate high-water mark of the whole cgroup,
including every descendant process, so it covers the Sage process and the
in-process GAP engine together.

## The harness

`results/issue588-cgroup-run.py` creates the container through the host Docker
Engine API (the work container has the daemon socket but not the `docker` CLI),
from the same `ghcr.io/dzackgarza/sage:develop` image the job runs in, with:

| setting | value |
| --- | --- |
| `HostConfig.Memory` | `4294967296` bytes (4 GiB) |
| `HostConfig.MemorySwap` | `4294967296` bytes, i.e. `memory.swap.max = 0` |
| `HostConfig.CgroupnsMode` | `private`, so `/sys/fs/cgroup` inside is the job's own cgroup |
| bind | `/home/runner/work` at `/__w`, so the branch's tree is the measured tree |
| `PYTHONPATH` | `/__w/sage-extensions/sage-extensions/src` (see below) |
| network | `none` |

Inside, the wrapper records `git rev-parse HEAD`, `memory.max`,
`memory.swap.max`, the pre-run `memory.peak`, the driver's complete output, the
driver's exit status, and the final `memory.peak` and `memory.events`.

### Two harness defects caught before the measurement

The image bakes an editable `sage_extensions` whose `.pth` names
`/repos/sage-extensions/src`, a copy of the repository at image-build time. That
copy predates the #588 release. The work container's venv names the branch, but
a fresh container from the image gets the baked copy, so the first two launches
measured the *old* source: the `Otilde` log's process high-water mark was
2683.68 MiB, the pre-fix level, not the fixed row's 1852–2165 MiB. Those runs
were killed and their logs kept as
`results/issue588-cgroup-Otilde-2026-12-08-wrong-source.log`. The harness now
sets `PYTHONPATH` to the branch's `src` (which precedes `site-packages` on
`sys.path`) and runs a preflight that refuses to start the row unless

* `sage_extensions.__file__` lies under `/__w/sage-extensions/sage-extensions/src/`;
* the loaded `orthogonal_quotients.py` contains the release's comment; and
* it prints that file's SHA-256.

The preflight reads `e975c7d1…f5639b6`, the branch file.

The second defect was the container's empty `HOME`: without a
`safe.directory`, `git` refused the bind-mounted checkout as foreign
(`dubious ownership`), so `sage_extensions.timing.current_commit()` — which
attributes each timing record to a revision — raised and the row stopped after
6.4 s. The `-no-git-trust.log` files record that. The wrapper now adds the
repository to `safe.directory` and prints `git_head=a6afe79d…`, which is the
`HEAD` the timing records name.

## The control: the limit is enforced

Before the rows, the same container allocated 64 MiB blocks without bound:

```
cgroup.memory.max=4294967296
allocated_mib=3968
bash: line 15:    11 Killed ...
exit_status=137
cgroup.memory.events=low 0 high 0 max 18 oom 1 oom_kill 1 oom_group_kill 0
```

The kernel killed the process at 3968 MiB of live allocation with `oom_kill 1`
and exit 137. A run that exceeded 4 GiB under this harness could not report
success; the envelope is real. Log:
`results/issue588-cgroup-control-2026-12-08.log`.

## The rows

Driver: `results/issue588-kernel-incidence-acceptance.py --group {Otilde,Otilde+}
--cap 5400`, the same streaming all-representative audit as the earlier full
rows. Each table cell is read from the run's log in this directory.

| quantity | `Otilde` | `Otilde+` |
| --- | ---: | ---: |
| cgroup limit `memory.max` | 4294967296 B | 4294967296 B |
| cgroup swap limit `memory.swap.max` | 0 | 0 |
| **cgroup aggregate peak `memory.peak`** | **1962532864 B (1871.62 MiB)** | **2181791744 B (2080.72 MiB)** |
| driver process `VmHWM` | 1938.27 MiB | 2148.02 MiB |
| `memory.events` | `max 0 oom 0 oom_kill 0` | `max 0 oom 0 oom_kill 0` |
| edges / line cusps / plane cusps | 569160 / 527 / 189720 | 569160 / 527 / 189720 |
| distinct plane spans | 189720 | 189720 |
| primitive totally isotropic representatives | 189720 | 189720 |
| ordered endpoint SHA-256 | `0b9b01d7…c04f` | `153f054f…7271` |
| driver exit status | 0 | 0 |

`Otilde` finished in 3407.6 s of driver work (its public incidence calls took
2125.4 s) with `memory.events = low 0 high 0 max 0 oom 0 oom_kill 0`: the row
never reached the cgroup limit, let alone tripped it, and the aggregate peak is
1871.62 MiB against the 4096 MiB cap — 2224 MiB of headroom. `Otilde+` finished
in 5031.6 s (calls 2291.4 s) with the same zero events and a peak of 2080.72
MiB, 2015 MiB of headroom. The `VmHWM` column (1938.27 and 2148.02 MiB) is a
different measurement: the driver process's own resident high-water mark from
`/proc/self/status`, not the quantity the cgroup limit enforces. Both are
reported; the enforced one is `memory.peak`.

Logs: `results/issue588-cgroup-Otilde-2026-12-08.log`,
`results/issue588-cgroup-Otilde-plus-2026-12-08.log`.

## What this establishes

The two rows complete with the same counts, the same ordered endpoint digests
and the same all-representative audit as the earlier 16 GiB-host measurements,
while the kernel enforces a 4 GiB ceiling on the whole job. The larger row's
aggregate peak, 2080.72 MiB, leaves 2015 MiB of headroom under the cap, and
neither row records a single `max` or `oom` event. The third acceptance clause
is therefore measured, not inferred from a smaller run, a prefix, a slope or a
process-local mark on a larger host.
