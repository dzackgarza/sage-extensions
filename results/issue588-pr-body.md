## What this changes

The kernel plane row of `Otilde(T_Co)` is 189720 cusps. The split walk that
reaches them, `_iter_splitting_isometries_in_im_rho` in
`src/sage_extensions/categories/orthogonal_quotients.py` (whose walk is
`_iter_splitting_isometries_in_im_rho_from_image`), keeps for each point of
its right-coset action the group element that reaches the point, its discriminant
image, and the word that spells it: one integral isometry of an eleven-dimensional
lattice per point. The walk already released those three slots when a point's last
child was yielded, but a point with no children is never a parent, so every leaf
kept its element for the frame's whole lifetime. On `T_Co`'s 189720-point tree the
leaves are the bulk of the row.

The change is 14 lines: a point now releases its value, image and spelling when
the point itself is yielded and has no remaining children, before it decrements
its parent. A point that the yield skips (an orbit representative of a non-trivial
left group) never decrements its parent's count, so the release stays conservative
exactly where a later chain could still reach the point.

The compact cusp representation this row reads was already on `main`: a cusp keeps
the plane's span (two Hermite rows) and builds the plane only when a reader asks
(`_ArithmeticCuspEngine.representative`). That is what removed the issue's original
12.29 GiB, the cost of one constructed parent per plane. What remained was the
walk's own per-point retention, and that is the only source change here.

The branch also corrects one test to read a fresh row: the incidence spends a
plane's registered lift as it walks (`release_isotropic_lift_of_span`), so a row an
earlier case has already walked no longer answers. The assertion is unchanged: the
span-keyed read and the plane-keyed read are one datum.

## Acceptance

Driver: `results/issue588-kernel-incidence-acceptance.py --group … --cap 5400`,
under a 7200 s outer bound, on the `divided-class` route. Each run walks the whole
row and rebuilds and checks every cusp's representative.

| quantity | `Otilde` | `Otilde+` |
| --- | ---: | ---: |
| public incidence calls | 2084.5 s | 2231.3 s |
| edges | 569160 | 569160 |
| line cusps | 527 | 527 |
| plane cusps | 189720 | 189720 |
| distinct plane spans | 189720 | 189720 |
| primitive totally isotropic representatives | 189720 | 189720 |
| line degrees | `(1080,)` | `(1080,)` |
| plane degrees | `(3,)` | `(3,)` |
| ordered endpoint SHA-256 | `0b9b01d7…c04f` | `153f054f…7271` |
| **peak `VmHWM`** (driver bound 2560 MiB) | **1949.82 MiB** | **2133.20 MiB** |
| launcher exit | 0 | 0 |

Logs: `results/issue588-full-Otilde-final-acceptance-green.log` and
`results/issue588-full-Otilde-plus-final-acceptance-green.log`; accumulated record
in `results/issue588-public-acceptance.md`. `Otilde`'s digest is the one every
earlier attempt of that row recorded; `Otilde+`'s is its own row's stable digest,
since the digest is over cusp positions and each row enumerates its orbits in its
own order. Neither run was a timeout.

**The release is what the measurement measures.** The same driver before and after,
on the same row: without it the row held 2699.59 MiB at position 40000 and was
terminated (`exit=143`, `results/issue588-full-Otilde-acceptance.log`), and
2661.79 MiB flat from position 80000 to 100000
(`results/issue588-full-Otilde-red.log`); with it the row is flat at 1949.82 MiB
from position 10000 to 189720 and exits 0.

**Reproduced independently at the source tip.** Both rows were run whole again at
`575c7b39`, the tip whose `src/` and `tests/` are byte-identical to this branch:
569160 edges over 527 line and 189720 plane cusps, 189720 distinct spans, every
representative primitive and totally isotropic, peaks **1962.01 MiB** (`Otilde`,
digest `0b9b01d7…c04f`) and **2142.37 MiB** (`Otilde+`), exit 0, no timeout
(`results/issue588-full-Otilde-tip575c7b39-2026-12-06.log`,
`results/issue588-full-Otildep-tip575c7b39-2026-12-06.log`).

Run again, whole, at the current head `8a7c5569` (source byte-identical to
`575c7b39`): `Otilde` completes at 189720 plane cusps, 189720 distinct spans,
189720 primitive totally isotropic representatives and 569160 edges over 527 line
cusps with peak **1852.37 MiB** in 4088 s; `Otilde+` completes at the same counts
with peak **2165.00 MiB** in 4579 s; both `exit=0`, neither a timeout
(`results/issue588-full-rows-head8a7c5569-2026-12-07.log`).

`Otilde+`'s rise from about 1991 MiB to 2133 MiB is the audit's own set of 189720
distinct spans, which the check must hold to state that they are distinct. The
representatives themselves are built, checked and dropped, not retained. Both peaks
are inside the 2560 MiB bound of a 4 GiB runner.

### The complete rows inside an enforced 4 GiB cgroup

A per-process `VmHWM` on a 16 GiB host is not the deployment runner's enforced
envelope, so both complete rows were also run inside a container whose memory
cgroup the kernel caps: `memory.max = 4294967296` (4 GiB) and `memory.swap.max = 0`,
with `CgroupnsMode: private` so `/sys/fs/cgroup` is the job's own cgroup
(`results/issue588-cgroup-run.py`). The wrapper records `memory.peak` (the
aggregate high-water mark of the whole job) and `memory.events`.

| quantity | `Otilde` | `Otilde+` |
| --- | ---: | ---: |
| cgroup limit `memory.max` | 4294967296 B | 4294967296 B |
| **cgroup peak `memory.peak`** | **1962532864 B (1871.62 MiB)** | **2181791744 B (2080.72 MiB)** |
| driver `VmHWM` | 1938.27 MiB | 2148.02 MiB |
| `memory.events` | `max 0 oom 0 oom_kill 0` | `max 0 oom 0 oom_kill 0` |
| edges / line / plane cusps | 569160 / 527 / 189720 | 569160 / 527 / 189720 |
| distinct spans / primitive representatives | 189720 / 189720 | 189720 / 189720 |
| ordered endpoint SHA-256 | `0b9b01d7…c04f` | `153f054f…7271` |
| exit | 0 | 0 |

The larger row's aggregate peak leaves 2015 MiB of headroom under the cap, and
neither row records a single `max` or `oom` event. A control that allocates past
the cap is killed at 3968 MiB with `oom_kill 1` and exit 137 in the same
container, so the ceiling is enforced before the rows are measured under it.

The measured bytes are pinned twice: the harness sets `PYTHONPATH` to the
branch's `src` (the image bakes an editable install that names an image-build
copy of the repository), and a preflight refuses to start the row unless the
imported module is that copy, carries the release, and reports
`source_sha256=e975c7d1…f5639b6` — the branch file. The first launch pair
measured the baked pre-fix copy (peak 2683.68 MiB, the red level) and was
discarded; its log is kept as
`results/issue588-cgroup-Otilde-2026-12-08-wrong-source.log`.

Logs: `results/issue588-cgroup-control-2026-12-08.log`,
`results/issue588-cgroup-Otilde-2026-12-08.log`,
`results/issue588-cgroup-Otilde-plus-2026-12-08.log`; full record in
`results/issue588-cgroup-runner-certification.md`.

### The row's own cost, separated from the run's peak

`results/issue588-span-row-cost.py` measures the retained row alone: it builds the
lattice and the subgroup, reads `VmHWM`, builds `subgroup.cusps(2)`, and reads again.
No `representative()` is called, so no plane is constructed.

| group | route `cusps(2)` takes | baseline | after the row | row increment | per plane |
| --- | --- | ---: | ---: | ---: | ---: |
| `Otilde+` (`stable_positive_orthogonal_group`) | proved direct Coble section, lazy | 305.54 MiB | 467.38 MiB | **161.84 MiB** | **894.5 B** |
| `Otilde` (`stable_orthogonal_group`) | generic orbit row, materialized | 297.75 MiB | 2157.57 MiB | **1859.82 MiB** | **10279 B** |

Both groups were measured; neither cell is an extrapolation. `Otilde+`'s row was
read three times (161.80, 161.70 and 161.84 MiB); `Otilde`'s once, when its cold
generic build finally completed in this container
(`results/issue588-span-row-Otilde.log`, 3315 s, all 189720 distinct spans,
`"acceptance": "complete"`). Against the removed representation's 69 570 B per
plane, the direct section is **77.8x** smaller and the generic row **6.8x**;
189720 planes cost 161.84 MiB and 1.82 GiB respectively instead of 12.29 GiB.
The generic row is larger because it is a *materialized* row of 189720 cusp
objects, while the direct section's row is lazy and builds each cusp only while
a reader walks it. `cusps(2)` takes the direct section only for
`stable_positive_orthogonal_group()`; the probe takes whichever route the
public call takes. Both readings are under the 2560 MiB bound, and `Otilde`'s
matches the whole-run peak's own account of itself: 1949.82 MiB is already the
mark at audit position 10000, with 179720 representatives still to build, so the
whole row's peak *is* the row build's peak. Full numbers, timings and the route
difference are in `results/issue588-span-row-cost.md`.

### The 4 GiB runner, enforced

The 2026-12-08 re-audit (`SE-588-PERF-01`) drew the right boundary: a process
`VmHWM` on a 16 GiB host is not the deployment runner's enforced envelope, so
the row has to be run *under* that limit, not beside it.
`results/issue588-cgroup-run.py` runs each complete row in a container with
`memory.max = 4294967296`, `memory.swap.max = 0` and a private cgroup namespace,
after a preflight that refuses to start unless the imported `sage_extensions` is
the branch's copy and carries the release (`source_sha256=e975c7d1…f5639b6`).
`memory.peak` is the aggregate high-water mark of the whole job. A control run
that allocates past the cap is OOM-killed at 3968 MiB (`oom_kill 1`, exit 137),
so the envelope is real before either row is measured under it.

| | `Otilde` | `Otilde+` |
| --- | ---: | ---: |
| cgroup aggregate peak `memory.peak` | 1962532864 B (**1871.62 MiB**) | 2181791744 B (**2080.72 MiB**) |
| driver `VmHWM` | 1938.27 MiB | 2148.02 MiB |
| `memory.events` | `max 0 oom 0 oom_kill 0` | `max 0 oom 0 oom_kill 0` |
| driver work / incidence calls | 3407.6 s / 2125.4 s | 5031.6 s / 2291.4 s |
| plane cusps / distinct spans / representatives | 189720 / 189720 / 189720 | 189720 / 189720 / 189720 |
| edges over line cusps | 569160 over 527 | 569160 over 527 |
| ordered endpoint SHA-256 | `0b9b01d7…c04f` | `153f054f…7271` |
| driver exit | 0 | 0 |

Both rows peak below 2.1 GiB against the 4 GiB cap — 2224 and 2015 MiB of
headroom — and neither records a single `max` or `oom` event, so the third
acceptance clause is measured inside the bound rather than inferred from a
smaller run, a prefix, a slope or a process-local mark on a larger host. Logs:
`results/issue588-cgroup-Otilde-2026-12-08.log`,
`results/issue588-cgroup-Otilde-plus-2026-12-08.log`; control:
`results/issue588-cgroup-control-2026-12-08.log`; record:
`results/issue588-cgroup-runner-certification.md`.

## The specification audit of 2026-12-06

Both findings ask for evidence rather than a different representation, and both are
answered by the driver at the same full-size input.

| finding | what answers it |
| --- | --- |
| **SE-588-PERF-01** — the acceptance must be the *whole* row's peak on 189720 planes, not an extrapolated slope, with route and input pinned and a real bound | `results/issue588-kernel-incidence-acceptance.py` is that pinned measurement. It prints `VmHWM`, the process high-water mark, which covers the in-process GAP engine Sage loads as libgap (the run is one process tree), at every 10000 representatives, and refuses the row when the final mark is `>= MEMORY_LIMIT_MIB = 2560`. The green logs are full 189720-plane runs: 1949.82 MiB and 2133.20 MiB, `exit=0`, no slope extrapolated, no timeout. The same finding asks the total peak to be separated from the *incremental row allocation*; `results/issue588-span-row-cost.py` does that by building the row and nothing else, with no `representative()` call at all (see below). |
| **SE-588-REP-02** — the public acceptance must be tied to the actual span-to-subobject construction, not to a bounded log of a few positions | The driver's second half walks *every* one of the 189720 returned cusps: it reads `cusp.span()`, refuses a repeated span, calls `cusp.representative()`, runs `_plane_contract_violation` on the built plane (rank two, primitive, induced Gram tensor the zero tensor of its own framing), counts it, and `del`s it before the next. The final record is `"primitive_totally_isotropic_planes": 189720` beside `"distinct_plane_spans": 189720`, and the mark is flat from position 10000 to 189720, so the rebuilt planes are released, not accumulated. |

## Tests

All run at this branch head. `git diff --name-only 575c7b39..HEAD -- src/
tests/` is empty, so the source is the bytes the full rows measured; the only
added `results/*.py` is the row-cost probe
(`results/issue588-span-row-cost.py`), which the driver does not import.

| command | result |
| --- | --- |
| `just test-file tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | 3 passed |
| `just test-file tests/lattices/test_the_lift_registry_carries_the_finite_element.sage` | 2 passed |
| `just test-file tests/lattices/test_a_cusp_row_admits_its_orbits.sage` | 5 passed |
| `just test-file tests/lattices/test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage` | 2 passed |
| `just test-file tests/lattices/test_a_dropped_plane_is_collected.sage` | 1 passed |
| `just test-file tests/lattices/test_a_plane_transport_builds_one_span.sage` | 1 passed |
| `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | 1 file, 0 findings |
| `tests/coble_gamma_co_2_incidence_rows.py --lattice 'U+U(2)+<-2>' --rows Otilde,Otilde+ --route divided-class --plane-class-index 0` | both rows 4 edges over 3 line and 2 plane cusps, digest `47249bbc…9085`, exit 0 |
| `results/issue588-public-slice.py --group {Otilde,Otilde+} --planes 3000` | 3000 primitive representatives, 3000 distinct spans, 9000 edges, 9000 distinct endpoint keys, plane degrees `[3]`, `retained_lifts: 0`, peaks 992.79 MiB (`Otilde`) and 959.39 MiB (`Otilde+`), exit 0 (`results/issue588-public-slice-tip575c7b39-2026-12-06.log`; a later re-run of the `Otilde` slice on a shared host peaked at 1017.81 MiB) |
| `just tensor-boundary` | 0 findings in `orthogonal_quotients.py`; the same 259 pre-existing tree-wide findings the detector reports without this change — the diff adds no `@`, `transpose`, `einsum` or `matmul` line |

A vertex of the incidence is still the finite-image-separated cusp, not its span,
which is why the small kernel rows keep their digest through this change.

Re-run again at this head (`ed3098a2` plus the cgroup record): the cusp/span
owner file passes 3, lint is 1 file 0 findings, and both small kernel rows of
`U+U(2)+<-2>` decide 4 edges over 3 line and 2 plane cusps with digest
`47249bbc…9085`. The two complete rows are then run under the enforced 4 GiB
cgroup, not merely under the driver's own `VmHWM` bound; see *The 4 GiB runner,
enforced* above.

The wider plane/cusp/split family — sixteen files that walk the same split
iterator, 50 test calls — passes every mathematical assertion
(`results/issue588-plane-family-2026-12-06.log`). Its non-zero exits are two
repo-wide checks this branch does not touch, and both are red on `main` as well:
the suite's 20 s per-call gate on `test_oplus_plane_orbit_split.sage`
(`25.6-26.1 s > 20 s` here, `26.12 s > 20 s` at `a3e283bc` in a detached
worktree while passing), and `test-lint` of two files that are byte-identical to
`main` (`1 files, 8 findings (TL09, TL10)`, `1 files, 6 findings (TL01, TL02)`).
`tests/lattices/test_special_orthogonal_split_building.sage` refuses at `16f95a64`
on `main` too: `ValueError: the plane row … cannot be computed by the coset walk of
the discriminant image`, the kernel-sign witness limitation its own message states.

## CI

No check has run on `itree/588`: `development.yml` triggers on `push` and
`workflow_dispatch`, a push made with the Actions token does not start a run, and
`gh workflow run development.yml --ref itree/588` is refused with
`403 Resource not accessible by integration` by the same token. The command for the
owner is:

```sh
gh workflow run development.yml --ref itree/588
```

The job it starts is `_qc.yml` at tier `test-ci`, i.e. `just test-ci`, whose
repository-owned half is the tensor-ownership detector reported above.

## Merge

`git merge-tree --write-tree origin/main itree/588` exits 0 with no conflict. On
`main` at `a3e283bc`, `origin/main` is an ancestor of the branch: it is ahead by
the specification and evidence commits and 0 behind. `src/` and
`tests/` change in exactly 2 files and 22 added lines (the 14-line release and
the 8-line cusp test); everything else is the approved specification
(`specs/588-compact-cusp-rows/`) and the `results/` evidence, whose file count
grows with each verification record and carries no claim of its own.

## Verification history

Every head on this branch re-ran the focused contracts, the small kernel rows and
both 3000-plane slices; `src/` and `tests/` are byte-identical to `575c7b39`
throughout (`git diff --name-only 575c7b39..HEAD -- src tests` is empty at the
branch tip), so those full-row numbers are measurements of these bytes.
`results/*.py` differs only by the added row-cost probe, which the driver does
not import. The re-runs are recorded in, in order:
`results/issue588-head-b3c38602-2026-12-06.log`,
`results/issue588-head-b3463fb6-2026-12-06.log`,
`results/issue588-tip-ef22b351-reverification-2026-12-07.log`,
`results/issue588-head-7c8edf12-reverification-2026-12-07.log`,
`results/issue588-focused-reverification-2026-12-07.log`,
`results/issue588-plan-focused-tests-2026-12-07.log`,
`results/issue588-head-25b6038a-reverification-2026-12-07.log`, and
`results/issue588-session-verification-2026-12-07b.log`,
`results/issue588-session-verification-2026-12-07c.log`,
`results/issue588-session-verification-2026-12-07d.log` and
`results/issue588-session-verification-2026-12-08.log` (the last at
`f11e59f4`: `src/` and `tests/` byte-identical to `575c7b39`, six owner files
3/2/5/2/1/1, lint 0 findings, both small kernel rows 4 edges over 3 line and
2 plane cusps with digest `47249bbc…9085`). The earlier records are at the
branch tip, and the last of them also re-ran at `a96ad038`: five owner files
pass 3/2/5/1/1, lint 0 findings, small kernel rows 4 edges over 3 line and 2
plane cusps with digest `47249bbc…9085`, `6JRS` 1 edge per group with digest
`99a357b6…a66c`, kernel rows agreeing with the ambient row.

## Pull-request status

No open pull request could be created from this job: `gh pr create`, the REST
`POST /pulls` route and a draft PR all return `GitHub Actions is not permitted to
create or approve pull requests`, and the repository's Actions setting is not
readable or writable by the installation (`403 Resource not accessible by
integration`, `admin: false`). Workflow dispatch is refused the same way, so no
CI run has started on this branch. At `f11e59f4` on 2026-12-08 the three routes
were probed once more and refused identically (`gh pr create`, REST `POST
/pulls`, GraphQL `createPullRequest` with the repository's actual node id
`R_kgDOVX2oZw`), and `GET /repos/…/actions/permissions` still answers `403
Resource not accessible by integration`; the record is
`results/issue588-pr-attempt-2026-12-08.log`. The full probe record and the
one-click compare page are in `results/issue588-open-pr-blocker.md`; the probes
at this head are `results/issue588-pr-attempt-2026-12-07d.log`,
`results/issue588-pr-attempt-2026-12-07h.log` and, at `0348ac8c`,
`results/issue588-pr-attempt-2026-12-07i.log` (which also re-runs the five owner
tests 3/2/5/1/1, lint 0 findings, and both small kernel rows at 4 edges over 3
line and 2 plane cusps with digest `47249bbc…9085`). Probed again at
`a6afe79d` on 2026-12-08 (`results/issue588-pr-attempt-2026-12-08b.log`):
GraphQL `createPullRequest` and the REST `POST /pulls` both still return
`GitHub Actions is not permitted to create or approve pull requests`, the REST
refusal still carries `x-accepted-github-permissions: pull_requests=write`, and
the only credential in the job is the `github-actions[bot]` installation token.

Closes #588
