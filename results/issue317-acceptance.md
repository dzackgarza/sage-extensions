# #317: the acceptance, item by item

The original acceptance has two clauses. Both hold on the current `main`; the
reopening of this issue was for the missing acceptance checklist, not for a
further computation. This note restores the checklist with the evidence that
decides each clause, and records the re-run that certifies it.

## 1. The genus enumeration is complete for `k = 1` and `k = 2`

**Original clause.** *The genus enumeration returns every class of the genus for
$k=1$ and $k=2$, with the Siegel mass formula (Conway–Sloane, SPLAG ch. 16) as
the completeness check.*

**Route.** `src/sage_extensions/categories/lattices.py`'s
`_genus_classes_through_the_chamber` implements Nikulin's correspondence
(Math. USSR Izv. 14 (1980), Thm. 1.14.2, p. 125; Prop. 1.15.1 and its proof,
pp. 128–129): the classes of the genus of `<-2k> + E8(-1)^2` are the `v^perp`
of the primitive `v` of square `2k` in `II_{1,17}`, one per orbit of its
Vinberg reflection group, whose fundamental chamber the library computes
(19 walls, each of square `-2` in the model's own form; Vinberg 1975,
Conway–Sloane, *SPLAG*, ch. 27). `_genus_classes` stops only when the summed
reciprocal automorphism orders of the classes equal the genus mass and refuses
a short family. The proved chamber bound of #334 replaced the earlier
`coordinate_bound = 10` and norm floor `-40` truncations; see
`results/issue334-chamber-bound.md`. For the definite branch Sage's own
mass-stopped `p`-neighbour traversal supplies the same closure check, and the
improper spinor-genus split is retained (CS99, ch. 15, §9.1, Thm. 14).

**Landing commits on `main`.**

| commit | what it delivered |
| --- | --- |
| `ba4c9b78f141a21cc5aeaf3bd1cbf2517c2acc08` | mass-stopped traversal and the `k = 1` genus test |
| `1ada2494cf` | every vector of the `E8` norm buckets in the chamber route |
| `f7c90d0eb6704ee71f8ef036ede851f4e39b1cdd` | proved chamber bound and the `k = 2` genus (#334) |
| `dc56ac5a73d663921df0da53c9a8a20c7a2ecd50` | the library's chamber route for both plane rows (#335) |

**Evidence.** `tests/lattices/test_genus_of_the_scattone_summands.sage` reads
the expected class numbers from cards `6JRX` and `6JRY` by tag and asserts
every returned class has the right genus, determinant and parity. Re-run on
the current tree:

* `test_the_degree_two_summand_genus_has_the_cards_class_count` — PASSED,
  4 classes (183.54 s call).
* `test_the_degree_four_summand_genus_has_the_cards_class_count` — PASSED,
  9 classes (220.21 s call).
* `test_the_degree_two_summand_genus_mass_is_the_siegel_mass` and
  `test_the_degree_four_summand_genus_mass_is_the_siegel_mass` — 2 PASSED in
  2.56 s; the independent genus masses are
  `2499347/9440684171518279680000` and
  `642332179/18881368343036559360000`, which the enumeration's reciprocal
  automorphism orders close exactly.
* `test_the_degree_two_summand_genus_through_the_unimodular_complement` and
  `test_the_degree_four_summand_genus_through_the_unimodular_complement`
  check the 19 chamber walls used by the proved route.

The QC wall-time gate flags the two enumeration tests at its 20 s per-call
ceiling; they are heavy acceptance cases run through the dedicated matrix
workflow, and both report `1 passed`. `just test-lint` on this file and the
plane-row file below reports `2 files, 0 findings`.

## 2. The plane rows match the cards by tag

**Original clause.** *The plane call returns the 6JRX and 6JRY plane rows, and
a test compares them with the card values by tag.*

**Route.** `lattice.Aut().isotropic_orbit_representatives(2)` and
`lattice.O_plus().isotropic_orbit_representatives(2)` are the public calls.
The `O` rows are the chamber route of `dc56ac5a`; the `O+` rows are the
double-coset route of #17 (DSH, arXiv:2302.01679v2, Lemma 3.6, p. 22), landed
at `e114deb48359edd94b898ec218cfc2efeb34974e` (#379). `tests/lattices/
test_scattone_plane_orbits.sage` reads every expectation with
`card_plane_orbit_row("6JRX"|"6JRY", "O"|"O+")` from
`tests/cards/lattice-database-enriques.json`, generated from
`dzackgarza/lattice-database` at the pin its `_provenance` names, and asserts
each returned plane is primitive, rank two and totally isotropic — so a wrong
object cannot pass by count alone. The card rows are `6JRX`: `O = 4`,
`O+ = 4`; `6JRY`: `O = 9`, `O+ = 9`.

**Landing commits on `main`.**

| commit | what it delivered |
| --- | --- |
| `29ce8f121d98948240a7f724ba550ae01157d8af` | the plane-row test reads the cards by tag (#335) |
| `dc56ac5a73d663921df0da53c9a8a20c7a2ecd50` | the `O` rows through the library's chamber route (#335) |
| `e114deb48359edd94b898ec218cfc2efeb34974e` | both `O+` rows equal their cards (#379) |

**Evidence.** Re-run on the current tree with
`just --justfile ~/ai-review-ci/justfiles/sage.just -d . sage-pytest-focus
--no-time-gates --timeout=1800 tests/lattices/test_scattone_plane_orbits.sage`:

* `test_the_card_inputs_are_the_published_rank_21_lattices` — PASSED.
* `test_6jrx_has_the_cards_plane_orbits_under_o` — PASSED, 4 planes (436.39 s).
* `test_6jry_has_the_cards_plane_orbits_under_o` — PASSED, 9 planes (1481.91 s).
* `test_6jrx_has_the_cards_plane_orbits_under_o_plus` — PASSED, 4 planes (284.47 s).
* `test_6jry_has_the_cards_plane_orbits_under_o_plus` — PASSED, 9 planes (1293.76 s).

The remaining three cases were run in a second process after the first run
reached its 1200 s outer cap with its first two cases passed; they reported
`3 passed in 3060.83s`. Every case exceeded
the QC 20 s per-call wall-time ceiling — these are deliberately heavy
acceptance cases, run with `--no-time-gates` as the dedicated matrix workflow
does — and each reports `passed`, with the card values read by tag and the
primitivity, rank and isotropy of every returned plane asserted. The earlier
recorded runs are `results/issue335-plane-row.md` (the `O` rows, 946.1 s and
1334.5 s) and `results/issue379-plane-rows-by-double-cosets.md` (both `O+`
rows).
