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

The logs are `results/issue588-full-Otilde-final-acceptance-green.log` and
`results/issue588-full-Otilde-plus-final-acceptance-green.log`; the accumulated
record is `results/issue588-public-acceptance.md`. `Otilde`'s digest is the one
every earlier attempt of that row recorded; `Otilde+`'s is its own row's stable
digest, since the digest is over cusp positions and each row enumerates its
orbits in its own order. Neither run was a timeout.

## Tests

Run at `5f1b1805`; the source is byte-identical to the two full green runs
above, and the only later commits touch this body, the acceptance record and
the fresh-row cusp test.

- `just test-file tests/lattices/test_a_cusp_names_its_plane_by_span.sage` — 3 passed.
- `just test-file tests/lattices/test_the_lift_registry_carries_the_finite_element.sage` — 2 passed.
- `just test-file tests/lattices/test_a_cusp_row_admits_its_orbits.sage` — 5 passed.
- `just test-file tests/lattices/test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage` — 2 passed.
- `just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage` — 0 findings.

`tests/lattices/test_special_orthogonal_split_building.sage` fails with
`ValueError: the plane row ... cannot be computed by the coset walk of the
discriminant image` at `16f95a64` on `main` as well, so it is a pre-existing
refusal (the kernel-sign witness limitation its own message states), not a
regression of the walk's release.

## CI

No check has run on `itree/588`: `development.yml` triggers on `push` and
`workflow_dispatch`, and a push made with the Actions token does not start a
workflow run (`gh run list --branch itree/588` is empty). Dispatch it for this
branch before merging:

```sh
gh workflow run development.yml --ref itree/588
```

Closes #588
