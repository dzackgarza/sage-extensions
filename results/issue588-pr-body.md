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

## Tests

Run at the branch tip; the invariant a reviewer can re-derive is

```sh
git diff --name-only 5f1b1805 HEAD -- src/ tests/    # empty
```

so the source *and* tests are the bytes the two full green rows above measured,
and every commit after `5f1b1805` touches only `results/` (`issue588-pr-body.md`,
`issue588-public-acceptance.md`, `issue588-small-kernel-head-2026-12-06.log`,
`issue588-public-slice-head-2026-12-06.log`). `5f1b1805` is the commit the two
full rows were built from.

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

`tests/lattices/test_special_orthogonal_split_building.sage` fails with
`ValueError: the plane row ... cannot be computed by the coset walk of the
discriminant image` at `16f95a64` on `main` as well, so it is a pre-existing
refusal (the kernel-sign witness limitation its own message states), not a
regression of the walk's release.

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
