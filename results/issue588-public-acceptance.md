# The public positive-kernel plane row exceeds its memory bound

Starting revision: `b2d369ff412cdbd53978f437200efd73f616fc32`.
Public operation: `Otilde+(T_Co).cusps(2)` streamed through
`divided_class_incidence_of_planes`, with every cusp representative rebuilt and
checked and every cusp and incidence object retained for the identity assertions.
The exact log is `issue588-public-Otilde-plus-3000-red.log`.

## Retained counterexample

| Quantity | Result |
| --- | ---: |
| revision | `b2d369ff412cdbd53978f437200efd73f616fc32` |
| requested planes | 3000 |
| planes fully checked | 3000 |
| comparison universe | 9000 line-plane candidates |
| primitive totally isotropic representatives | 3000 |
| distinct integral Hermite spans | 3000 |
| distinct endpoint keys | 9000 |
| endpoint, containment, or divided-class failures | 0 |
| line vertices present | 458 |
| distinct plane degrees | {3} |
| line-degree range | 8--1080 |
| `retained_isotropic_lift_count()` at every checkpoint | 0 |
| elapsed in the public operation and audits | 1087.1997 s |
| own-process VmHWM | 2838.1484 MiB |
| peak tree RSS | 2842 MiB |
| peak single-process VmHWM | 2845 MiB |
| launcher exit | 1 |

The run completed all mathematical checks in its declared 3000-plane universe,
then failed `high_water < 2560` as required. Its tree peak exceeds the issue's
2.5 GiB limit by 282 MiB. It was not killed and did not time out. The earlier
argument-selection timeout is not evidence. The failed `cProfile` attempt, which
never reached its line row, is also not evidence.

Zero registered lifts at every checkpoint rules out the split's own lift
registry as the retained source. The remaining source is in the direct positive
materialization and its downstream certificate representation; it has not yet
been separated. No full 189720-plane or 569160-edge run is accepted or claimed.

## Related slices

The public `Otilde` slice at the same revision checks 1000 primitive planes and
spans and 3000 distinct endpoint records at 68.0699 s and 959 MiB peak tree RSS,
with zero retained lifts. The retained #585 certificate compares the old and new
complete relations at 27, 297, and 2997 records with no disagreement. Its seed
plane is excluded; these public slices include the seed and therefore have 30,
300, and 3000 candidate edges at the same sizes.

The 1000-plane positive slice checks all 3000 candidates in 454.0993 s at 1594
MiB, so no smaller pilot substitutes for full acceptance.
