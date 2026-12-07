## What this changes

The kernel plane row of `Otilde(T_Co)` is 189720 cusps. The split walk that
reaches them (`_iter_splitting_isometries_in_im_rho`) keeps, for a point of its
right-coset action, the group element that reaches the point, its discriminant
image, and the word that spells it — one integral isometry of an
eleven-dimensional lattice per point. The walk already released a point's three
slots when its last child was yielded, but a point with no children is never a
parent, so every leaf of the walk's tree kept its element for the frame's whole
lifetime, and on `T_Co`'s 189720-point tree the leaves are the bulk of the row.
The walk now releases each point's value, image and spelling when the point
itself is yielded and has no remaining children, before it decrements its
parent, so leaves are released too. A point that the yield skips (an orbit
representative of a non-trivial left group) never decrements its parent's
count, so the release stays conservative exactly where a later chain could
still reach the point.

The cusp representation this row reads was already on `main`: a cusp keeps the
plane's span (two Hermite rows) and builds the plane only when a reader asks
(`_ArithmeticCuspEngine.representative`). What remained was the walk's own
per-point retention, and that is the source change here.

The branch also records the complete acceptance and corrects the cusp test to
read a fresh row: the incidence spends a plane's registered lift as it walks
(`release_isotropic_lift_of_span`), so a row an earlier test has walked no
longer answers. The test's assertion — the span-keyed read and the plane-keyed
read are one datum — is unchanged.

## Acceptance, measured on both rows

Driver unchanged: `results/issue588-kernel-incidence-acceptance.py --group ...
--cap 5400`, under a 7200 s outer bound. Each run rebuilt and checked every
cusp's representative.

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
| ordered endpoint SHA-256 | `0b9b01d7...c04f` | `153f054f...7271` |
| **peak VmHWM** | **1949.82 MiB** | **2133.20 MiB** |
| total | 3265.6 s | 4945.7 s |
| launcher exit | 0 | 0 |

What this branch changes is the walk's own retention, and the same driver
measures it before and after on the same row: with the release absent the row
held 2699.59 MiB at position 40000 and was terminated (`# exit=143`,
`results/issue588-full-Otilde-acceptance.log`) and 2661.79 MiB flat from position
80000 to 100000 (`results/issue588-full-Otilde-red.log`); with it the row is flat
at 1949.82 MiB from position 10000 to 189720 and exits 0. The issue's own
starting point is 12.29 GiB, the coefficient of one constructed parent a plane,
which the span cusps on `main` had already removed.

`Otilde+`'s rise from 1991.41 MiB to 2133.20 MiB is the audit's own set of
189720 distinct spans, which the driver must hold to state that they are
distinct. The representatives themselves are built, checked and dropped, not
retained. Both peaks are inside the 2560 MiB bound of a 4 GiB runner.

The `Otilde` row was also re-run whole at the tip of this branch
(`results/issue588-full-Otilde-rerun-2026-12-06.log`): 569160 edges over 527
line and 189720 plane cusps, all 189720 spans distinct and every
representative primitive and totally isotropic, ordered endpoint SHA-256
`0b9b01d7...c04f`, peak 1936.10 MiB, exit 0.

The logs are `results/issue588-full-Otilde-final-acceptance-green.log` and
`results/issue588-full-Otilde-plus-final-acceptance-green.log`; the accumulated
record is `results/issue588-public-acceptance.md`. `Otilde`'s digest is the one
every earlier attempt of that row recorded; `Otilde+`'s is its own row's stable
digest, since the digest is over cusp positions and each row enumerates its
orbits in its own order. Neither run was a timeout.

## The specification audit of 2026-12-06

Two findings were filed against this issue after the full rows first ran. Both
ask for evidence rather than a different representation, and both are answered
by the driver, at the same full-size input.

| finding | what answers it |
| --- | --- |
| SE-588-PERF-01 — the acceptance is the *whole* row's peak on 189720 planes, not an extrapolated slope, measured with the route and input pinned and a real bound | `results/issue588-kernel-incidence-acceptance.py` is that pinned measurement: it prints `VmHWM` (the process high-water mark, which covers the in-process GAP engine Sage loads as libgap — the run is one process tree) at every 10000 representatives and refuses the row when the final high-water mark is `>= MEMORY_LIMIT_MIB = 2560`. The green logs are the full 189720-plane runs on the `divided-class` route with the driver's `--cap 5400`: 1949.82 MiB and 2133.20 MiB, both `exit=0`. No slope is extrapolated, and neither run is a timeout. |
| SE-588-REP-02 — the public acceptance must be tied to the actual span-to-subobject construction, not merely to a bounded log of a few positions | the same driver's second half walks *every* one of the 189720 returned cusps: it reads `cusp.span()`, refuses a repeated span, calls `cusp.representative()`, runs `_plane_contract_violation` on the built plane (rank two, primitive, induced Gram tensor the zero tensor of its own framing), counts it, and drops it (`del plane`) before the next. The final record is `"primitive_totally_isotropic_planes": 189720` beside `"distinct_plane_spans": 189720`, and the high-water mark is flat at 1949.82 MiB from position 10000 to 189720 on `Otilde`, so the rebuilt representatives are released, not accumulated. No plane is retained and no ordering of representatives is required by the check. |

## Tests

Run at the branch tip. The two full rows above were measured at `5f1b1805`;
`itree/588` later merged `origin/main` twice. `11f49cb2` brings only `AGENTS.md`,
`src/sage_extensions/categories/modules/pure/modules.py` (#646) and
`tests/rings/test_a_matrix_ring_divides_only_by_its_units.sage`; `6bf0e922`
merges `a3e283bc`, which changes only `specs/588-compact-cusp-rows/`. Neither is
on this change's path. The two files this branch changes are still the measured
bytes:

```sh
git diff --name-only 5f1b1805 HEAD -- \
    src/sage_extensions/categories/orthogonal_quotients.py \
    tests/lattices/test_a_cusp_names_its_plane_by_span.sage    # empty
```

Every commit after `5f1b1805` touches `results/`, the cusp test's fresh-row
read, or one of those merges. At the merged tip `11f49cb2` the focused
contracts, the small kernel rows and both 3000-plane slices were run again
(below), and the whole `Otilde` row was re-run at the merged tip as well; the
cusp contract was run again at `6bf0e922` over `main` `a3e283bc`
(`3 passed in 28.68s`).

- `just test-file tests/lattices/test_a_cusp_names_its_plane_by_span.sage` — 3 passed in 15.79 s.
- `just test-file tests/lattices/test_the_lift_registry_carries_the_finite_element.sage` — 2 passed in 6.02 s.
- `just test-file tests/lattices/test_a_cusp_row_admits_its_orbits.sage` — 5 passed in 14.99 s.
- `just test-file tests/lattices/test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage` — 2 passed in 3.24 s.
- `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` — 0 findings.
- `tests/coble_gamma_co_2_incidence_rows.py --lattice U+U(2)+<-2> --rows Otilde,Otilde+ --route divided-class --plane-class-index 0` — both rows decided, 4 edges over 3 line and 2 plane cusps, digest `47249bbc…9085`, exit 0.
- `results/issue588-public-slice.py --group {Otilde,Otilde+} --planes 3000` — both green: 3000 primitive representatives, 3000 distinct plane spans, 9000 edges, plane degrees `[3]`, 0 retained lifts, peak 984.07 MiB and 952.81 MiB, exit 0 (`results/issue588-public-slice-head-2026-12-06.log`), and again at this tip at 987.95 MiB and 954.13 MiB (`results/issue588-public-slice-tip-2026-12-06.log`); the whole `Otilde` row was re-run at the tip too (`results/issue588-full-Otilde-tip-2026-12-06.log`).

The small kernel rows were recomputed on the delivered source
(`results/issue588-small-kernel-head-2026-12-06.log`): on `U+U(2)+<-2>` both
`Otilde` and `Otilde+` return four distinct edges over three line and two plane
cusps with line degrees `[1, 2]`, plane degrees `[2]` and the unchanged ordered
endpoint digest `47249bbc…9085`. A vertex is still the finite-image-separated
cusp, not its span.

At the merged tip `11f49cb2` these were run again, so the numbers above are not
carried over from an earlier commit:

- `test_a_cusp_names_its_plane_by_span` 3 passed (22.70 s),
  `test_the_lift_registry_carries_the_finite_element` 2 passed (8.33 s),
  `test_a_cusp_row_admits_its_orbits` 5 passed (22.29 s),
  `test_a_proper_stabilizer_image_splits_the_divided_class_fibre` 2 passed
  (4.49 s); `just test-lint` on the cusp test 1 file, 0 findings;
- the small kernel rows on `U+U(2)+<-2>` again decide four edges over three
  line and two plane cusps with digest `47249bbc…9085` for both groups
  (`results/issue588-small-kernel-merged-tip-2026-12-06.log`);
- the wider plane/cusp/split family — sixteen files that walk the same split
  iterator, 50 test calls — passes every assertion
  (`results/issue588-plane-family-2026-12-06.log`). Its four non-zero exits are
  two repo-wide checks this branch does not touch: the 20 s test-call
  performance gate, which is already red at `24.61 s > 20 s` when the same test
  runs against `origin/main`'s walk on this four-core runner, and the test lint
  of two files that are byte-identical to `main` (`1 files, 8 findings (TL09,
  TL10)` and `1 files, 6 findings (TL01, TL02)`);
- the 3000-plane public slices are green for both groups: 3000 primitive
  representatives, 3000 distinct plane spans, 9000 edges, 9000 distinct
  endpoint keys, plane degrees `[3]`, 0 retained lifts, peaks 992.49 MiB
  (`Otilde`, 142.36 s) and 956.88 MiB (`Otilde+`, 260.41 s), exit 0
  (`results/issue588-public-slice-merged-tip-2026-12-06.log`);
- the whole `Otilde` row at this tip
  (`results/issue588-full-Otilde-merged-tip-2026-12-06.log`) returns 569160
  edges over 527 line and 189720 plane cusps, 189720 distinct spans and 189720
  primitive totally isotropic representatives, digest `0b9b01d7...c04f`,
  **peak 1962.06 MiB flat from position 10000 to 189720**, exit 0. That run
  shared the host with the two slices, which is why its public calls took
  2681.9 s against 2084.5 s isolated; the memory bound it measures is the
  process's own high-water mark.

The delivered tip `74930bd9` merges `origin/main`'s planning artifacts for this
work unit (`specs/588-compact-cusp-rows/`); `git diff --name-only 11f49cb2 HEAD
-- src/ tests/` is empty, so its source and test are the ones measured above.
At that tip the four tests and the lint above were run again (3 passed / 2
passed / 5 passed / 2 passed, `1 files, 0 findings`), and both 3000-plane
public slices were re-run: 3000 primitive representatives, 3000 distinct plane
spans, 9000 edges, 9000 distinct endpoint keys, plane degrees `[3]`, 0 retained
lifts, peaks 987.86 MiB (`Otilde`) and 966.40 MiB (`Otilde+`), exit 0
(`results/issue588-public-slice-spec-tip-2026-12-06.log`). The two task boxes
`specs/588-compact-cusp-rows/tasks.md` T001 and T002 are closed against that
evidence.

`tests/lattices/test_special_orthogonal_split_building.sage` fails with
`ValueError: the plane row ... cannot be computed by the coset walk of the
discriminant image` at `16f95a64` on `main` as well, so it is a pre-existing
refusal (the kernel-sign witness limitation its own message states), not a
regression of the walk's release.

### Verification at `b3c38602` (this run, 2026-12-06)

`git diff --name-only 5f1b1805 HEAD -- \
    src/sage_extensions/categories/orthogonal_quotients.py \
    tests/lattices/test_a_cusp_names_its_plane_by_span.sage` is empty, so the
walk and the cusp test are the bytes the two full rows measured. Re-run at
this head:

| command | result |
| --- | --- |
| `just test-file tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | `3 passed in 27.35s` |
| `just test-file tests/lattices/test_the_lift_registry_carries_the_finite_element.sage` | `2 passed in 10.25s` |
| `just test-file tests/lattices/test_a_cusp_row_admits_its_orbits.sage` | `5 passed in 26.89s` |
| `just test-file tests/lattices/test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage` | `2 passed in 5.81s` |
| `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | `1 files, 0 findings` |
| the small kernel rows on `U+U(2)+<-2>` | both rows `4 edges over 3 line cusps and 2 plane cusps`, digest `47249bbc…9085`, exit 0 |
| the 3000-plane public slices | `Otilde` 3000 primitive representatives / 3000 distinct spans / 9000 edges, peak 989.99 MiB; `Otilde+` the same counts, peak 959.41 MiB; `0` retained lifts on both, exit 0 |

Logs: `results/issue588-head-b3c38602-2026-12-06.log`,
`results/issue588-small-kernel-b3c38602-2026-12-06.log` and
`results/issue588-public-slice-b3c38602-2026-12-06.log`.

### Verification at `b3463fb6` (this run, 2026-12-06)

The branch head after the merge of `origin/main`'s `#646`. The two paths this
change owns are still the bytes the full rows measured
(`git diff --name-only 5f1b1805 HEAD -- src/sage_extensions/categories/orthogonal_quotients.py
tests/lattices/test_a_cusp_names_its_plane_by_span.sage` is empty); the only
`src/` path that differs from `5f1b1805` is `categories/modules/pure/modules.py`,
which arrived from `main` in merge `6bf0e922`. Re-run at this head:

| command | result |
| --- | --- |
| `just test-file tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | `3 passed in 28.34s` |
| `just test-file tests/lattices/test_the_lift_registry_carries_the_finite_element.sage` | `2 passed in 10.43s` |
| `just test-file tests/lattices/test_a_cusp_row_admits_its_orbits.sage` | `5 passed in 26.84s` |
| `just test-file tests/lattices/test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage` | `2 passed in 5.73s` |
| `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | `1 files, 0 findings` |
| the small kernel rows on `U+U(2)+<-2>` | both rows `4 edges over 3 line cusps and 2 plane cusps`, digest `47249bbc…9085`, exit 0 |
| the 3000-plane public slices | `Otilde` 3000 primitive representatives / 3000 distinct spans / 9000 edges / 9000 distinct endpoint keys, peak 993.30 MiB; `Otilde+` the same counts, peak 964.74 MiB; `0` retained lifts on both, exit 0 |

Logs: `results/issue588-head-b3463fb6-2026-12-06.log`,
`results/issue588-small-kernel-b3463fb6-2026-12-06.log` and
`results/issue588-public-slice-b3463fb6-2026-12-06.log`.

### Verification at the delivered source tip `575c7b39` (2026-12-07)

The source tip the full rows below were measured at, after the planning merge.
Every later commit on the branch is a results log, an acceptance record or a
pull-request attempt record, so `git diff --name-only 575c7b39 HEAD -- src/
tests/` is empty and the measured bytes are the branch's bytes. The two paths
this change owns are still the bytes the full rows below measured, and
`git diff --name-only 11f49cb2 HEAD -- src/ tests/` is empty; the only
`src/` and `tests/` differences from `5f1b1805` are `origin/main`'s
`categories/modules/pure/modules.py` and
`tests/rings/test_a_matrix_ring_divides_only_by_its_units.sage`.

| command | result |
| --- | --- |
| the four focused owner tests | `3 passed in 34.40s`, `2 passed in 11.24s`, `5 passed in 29.41s`, `2 passed in 6.15s` |
| `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | `1 files, 0 findings` |
| the small kernel rows on `U+U(2)+<-2>` | both rows `4 edges over 3 line cusps and 2 plane cusps`, digest `47249bbc…9085`, exit 0 |
| the 3000-plane public slices | `Otilde` 3000 primitive representatives / 3000 distinct spans / 9000 edges / 9000 distinct endpoint keys, peak 992.79 MiB; `Otilde+` the same counts, peak 959.39 MiB; `0` retained lifts on both, exit 0 |
| the whole `Otilde` row | 569160 edges over 527 line and 189720 plane cusps, 189720 distinct spans, 189720 primitive totally isotropic representatives, digest `0b9b01d7…c04f`, **peak 1962.01 MiB**, 5223.9 s, exit 0 |
| the whole `Otilde+` row | the same counts, **peak 2142.37 MiB**, 7880.0 s, exit 0 |

Logs: `results/issue588-full-Otilde-tip575c7b39-2026-12-06.log`,
`results/issue588-full-Otildep-tip575c7b39-2026-12-06.log`,
`results/issue588-small-kernel-tip575c7b39-2026-12-06.log` and
`results/issue588-public-slice-tip575c7b39-2026-12-06.log`.

Both peaks are the whole row's `VmHWM` under the driver's 2560 MiB bound, and
both are flat from position 10000 to 189720 on the incidence part; `Otilde+`'s
rise from 2002.08 MiB at position 70000 to 2142.37 MiB at the end is the audit's
own set of 189720 distinct spans, which the check must hold to state that they
are distinct. Neither run was a timeout.

The delivered head `ef22b351` adds only records, the specification and this
body after `575c7b39`; `git diff --name-only 575c7b39..HEAD -- src/ tests/
results/*.py` is empty. Re-verified there: the six focused owner tests pass
(3/2/5/2/1/1), the small kernel rows decide 4 edges over 3 line and 2 plane
cusps with digest `47249bbc…9085` for both groups, and both 3000-plane slices
return 3000 primitive representatives, 3000 distinct plane spans, 9000 edges,
9000 distinct endpoint keys and `retained_lifts: 0` (peaks 993.24 and 959.70
MiB). Log: `results/issue588-tip-ef22b351-reverification-2026-12-07.log`.

### Verification at the branch head `7c8edf12` (2026-12-07)

`git diff --name-only 575c7b39..HEAD -- src/ tests/ results/*.py` is empty, so
the source is the bytes the two full rows above measured. Re-run at this head:

| command | result |
| --- | --- |
| the four focused owner tests | `3 passed in 21.29s`, `2 passed in 7.80s`, `5 passed in 20.41s`, `2 passed in 4.39s` |
| `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | `1 files, 0 findings` |
| the small kernel rows on `U+U(2)+<-2>` | both rows `4 edges over 3 line cusps and 2 plane cusps`, digest `47249bbc…9085`, exit 0 |
| the 3000-plane public slices | `Otilde` 3000 primitive representatives / 3000 distinct spans / 9000 edges / 9000 distinct endpoint keys, peak 987.67 MiB; `Otilde+` the same counts, peak 971.50 MiB; `0` retained lifts on both, exit 0 |

Log: `results/issue588-head-7c8edf12-reverification-2026-12-07.log`.

The branch merges into `origin/main` (`a3e283bc`) with no conflict: a trial
`git merge-tree --write-tree origin/main itree/588` exits 0 and reports none,
and the diff is 54 files, `+3165 -2` — 14 added lines in
`orthogonal_quotients.py`, 8 in the cusp test, the rest the specification and
the `results/` evidence.

## CI

No check has run on `itree/588`: `development.yml` triggers on `push` and
`workflow_dispatch`, a push made with the Actions token does not start a
workflow run, and `gh workflow run development.yml --ref itree/588` is refused
with `HTTP 403: Resource not accessible by integration` by the same token. The
ready command for the owner is:

```sh
gh workflow run development.yml --ref itree/588
```

The job it starts is `_qc.yml` at tier `test-ci`, i.e. `just test-ci` here, whose
repository-owned half is the tensor-ownership detector. Run at this head,
`just tensor-boundary` reports **0 findings in
`src/sage_extensions/categories/orthogonal_quotients.py`** and the same 259
pre-existing tree-wide findings the detector reports without this change: the
diff adds no `@`, `transpose`, `einsum` or `matmul` line at all.

Closes #588

## Fresh re-verification at the branch head `ec250f64`

After the last merge and the delivered-tip runs, the focused owner contracts were
run once more at this branch head (`ec250f643f1eb1d91e5ddc31b26ba8ae5ac7d7ef`):

```sh
git diff --name-only 575c7b39..HEAD -- src/ tests/ results/*.py   # empty
just test-file tests/lattices/test_a_cusp_names_its_plane_by_span.sage             # 3 passed in 21.12s
just test-file tests/lattices/test_the_lift_registry_carries_the_finite_element.sage  # 2 passed in 7.77s
just test-file tests/lattices/test_a_cusp_row_admits_its_orbits.sage               # 5 passed in 20.27s
just test-file tests/lattices/test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage  # 2 passed in 4.39s
just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage             # 1 file, 0 findings
```

The source is byte-identical to the measured tip `575c7b39`, so the full-row
measurements (189720 plane cusps, 189720 distinct spans, 189720 primitive
totally isotropic representatives, 569160 edges, peaks 1962.01 / 2142.37 MiB,
`exit=0`) are measurements of this branch's own bytes.
Log: `results/issue588-focused-reverification-2026-12-07.log`.

Closes #588

## Every plan-named focused test, run at the branch head `7d7edb2b` (2026-12-07)

`plan.md` names five existing tests. All have now been run at this head, whose
`src/` and `tests/` are byte-identical to the measured tip `575c7b39`:

| test | result |
| --- | --- |
| `test_a_cusp_names_its_plane_by_span.sage` | `3 passed in 16.68s`, exit 0 |
| `test_the_lift_registry_carries_the_finite_element.sage` | `2 passed in 6.46s`, exit 0 |
| `test_a_cusp_row_admits_its_orbits.sage` | `5 passed in 16.67s`, exit 0 |
| `test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage` | `2 passed in 3.36s`, exit 0 |
| `test_a_dropped_plane_is_collected.sage` | `1 passed in 0.71s`, exit 0 |
| `test_a_plane_transport_builds_one_span.sage` | `1 passed in 0.64s`, exit 0 |

`test_oplus_plane_orbit_split.sage` passes all eleven of its mathematical cases
(`11 passed in 50.03s`), but its focused recipe exits nonzero on two defects
that are **pre-existing on `main`, not caused by this branch**:

- `just test-lint` reports 8 findings in it (`TL10 len()` at 142, 182, 321,
  351, 354, 356; `TL09` at 191, 318).
- The suite's 20 s per-call gate reports
  `test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits: 25.6-26.1 s > 20 s`.

The file is byte-identical to `origin/main`
(`b7d1baf9…f547444f9` on both sides), and the same case at `origin/main`
(`a3e283bc`) in a detached worktree reports `26.12 s > 20 s` while passing. The
branch is within noise of main (25.59-25.77 s), so the 14-line release is not
the cause. Both are defects of that test file and belong to their own work; this
branch neither introduces nor hides them.

Log: `results/issue588-plan-focused-tests-2026-12-07.log`.

Closes #588

## Fresh verification at the branch head `25b6038a` (2026-12-07)

`src/` and `tests/` are byte-identical to the measured tip `575c7b39`
(`git diff --name-only 575c7b39..HEAD -- src/ tests/` is empty), so the full-row
measurements above are measurements of these bytes. Re-run at this head:

| command | result |
| --- | --- |
| the six focused owner tests | `3 passed in 19.78s`, `2 passed in 6.64s`, `5 passed in 15.98s`, `2 passed in 3.45s`, `1 passed in 0.75s`, `1 passed in 0.61s`, all exit 0 |
| `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` | `1 files, 0 findings` |
| the small kernel rows on `U+U(2)+<-2>` | both rows `4 edges over 3 line cusps and 2 plane cusps`, digest `47249bbc…9085`, exit 0 |
| the 3000-plane public slices | `Otilde` 3000 primitive representatives / 3000 distinct plane spans / 9000 edges / 9000 distinct endpoint keys, `retained_lifts: 0`, peak 990.42 MiB; `Otilde+` the same counts, peak 959.53 MiB; exit 0 both |

Log: `results/issue588-head-25b6038a-reverification-2026-12-07.log`.

Closes #588
