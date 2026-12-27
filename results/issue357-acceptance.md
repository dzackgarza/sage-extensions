# #357: the acceptance, item by item

The mathematical work landed on `main` at `ed571ba9610f5a7ba63a7b0b665f2eae800e2c7e`
(the #351 hypotheses checked on `T_Co`), `abd795b53c7c12833b10d82714e8215b4c9abe2a`
(both rows returned through the public call), `1ae9568197894256e7fd45e294c12ecdb7c142f8`
(the recorded counts compared with the page proof), `4533f0fdbeb4e450f3e69ed096578b49a3536e29`
(the test asserts what the cited construction guarantees; closure) and
`f5b5f30285cc3cdbfc9667950f4ef42190f02399` (the count asserted as the number of
nonzero isotropic classes of the discriminant form). The issue was closed at
`4533f0fdbe` and reopened with exactly one stated reason: it had no acceptance
or closure checklist. This note restores every acceptance clause of the
original body without narrowing any of them, and names the commit, test or run
that decides each one. It is the durable copy of the checklist written to the
issue body; no computation in it is new.

## 1. Both rows return through `isotropic_orbit_representatives(1)` on the subgroup

**Original clause.** *When this closes, the public call returns on $T_{Co}$
(`NamedLattices.Tco`, Dolgachev–Kondō 2013 eq. (3.6), p. 513) the orbits of
primitive isotropic vectors under $\widetilde O(T_{Co})=\ker\rho$ and under
$\widetilde O^+(T_{Co})$, with a representative and the index over its finite
class for each orbit. Acceptance: both rows return through
`isotropic_orbit_representatives(1)` on the subgroup.*

**Route.** `NamedLattices.Tco` is built from the cited formula `⟨2⟩ + E(2)`,
`E = U + E8(-1)` (D. Dolgachev and S. Kondō, *Enriques surfaces and
Borel–Weil–Bott type duality*, Izv. Math. 77:3 (2013), §3 eq. (3.6), printed
p. 513). The two public calls are
`Tco.stable_orthogonal_group().isotropic_orbit_representatives(1)` for
$\widetilde O(T_{Co})=\ker\rho$ and
`Tco.stable_orthogonal_group().intersection(Tco.O_plus()).isotropic_orbit_representatives(1)`
for $\widetilde O^+(T_{Co})=\ker(\rho,\mathrm{sn})$. They enter
`_subgroup_isotropic_orbit_representatives` (`src/sage_extensions/categories/orthogonal_quotients.py`)
and, at rank one, `_line_orbit_from_divided_classes`, which returns one
primitive isotropic line subobject per double coset; each subobject carries its
inclusion into `Tco`, so it is a representative of the orbit it names.

**Evidence.** `tests/lattices/test_the_coble_lattice_otilde_and_otilde_plus_line_rows.sage`
calls exactly those two operations, and asserts every returned subobject is a
rank-one primitive totally isotropic subobject of `Tco`. The runs behind it
(`abd795b5`): one background process, the second row reusing the first's
ambient stage and gate, the `Otilde` row returned **527** representatives in
1934.1 s and the `Otilde+` row returned **527** in 294.0 s (2299.4 s total,
1176 MiB peak tree RSS under a 6144 MiB guard); every representative was a
primitive isotropic vector of divisor 2 with a nonzero divided class.
Re-verified on `main` (Sage 11.0.rc0, 2026-12-20, this session, HEAD after f40beb0f): `tests/lattices/test_the_stable_line_orbit_row_returns_on_the_coble_lattice.sage` passed (`1 passed in 18.08s`, call 17.13s). `tests/lattices/test_the_coble_lattice_otilde_and_otilde_plus_line_rows.sage` passed with `--no-time-gates --timeout=3600` (`1 passed in 270.97s (0:04:30)`, call 270.30s; the 20 s per-call wall-time gate is deliberately lifted for this heavy acceptance case). `just test-lint` on the file reported `1 files, 0 findings`. Re-verified on `origin/main` HEAD `5e9c6169` (Sage 11.0.rc0, 2026-12-21, this session): `SAGE_BIN=/sage/.venv/bin/sage just test tests/lattices/test_the_stable_line_orbit_row_returns_on_the_coble_lattice.sage -q` passed (`1 passed in 14.83s`, call 14.06s). `SAGE_BIN=/sage/.venv/bin/sage just test tests/lattices/test_the_coble_lattice_otilde_and_otilde_plus_line_rows.sage --no-time-gates --timeout=3600 -q` passed (`1 passed in 229.66s (0:03:49)`, call 229.09s). Re-verified on `origin/main` HEAD `bc4f1142` (Sage 11.0.rc0, 2026-12-22): `SAGE_BIN=/sage/.venv/bin/sage just test tests/lattices/test_the_stable_line_orbit_row_returns_on_the_coble_lattice.sage -q` passed (`1 passed in 13.76s`, call 13.07s). `SAGE_BIN=/sage/.venv/bin/sage just test tests/lattices/test_the_coble_lattice_otilde_and_otilde_plus_line_rows.sage --no-time-gates --timeout=3600 -q` passed (`1 passed in 206.91s (0:03:26)`, call 206.38s). Re-verified on `origin/main` HEAD `1cb6d7e7` (Sage 11.0.rc0, 2026-12-23, this session): `SAGE_BIN=/sage/.venv/bin/sage just test tests/lattices/test_the_stable_line_orbit_row_returns_on_the_coble_lattice.sage -q` passed (`1 passed in 15.01s`, call 14.24s). `SAGE_BIN=/sage/.venv/bin/sage just test tests/lattices/test_the_coble_lattice_otilde_and_otilde_plus_line_rows.sage --no-time-gates --timeout=3600 -q` passed (`1 passed in 228.69s (0:03:48)`, call 228.11s). Re-verified on `origin/main` HEAD `958e33ab` (Sage 11.0.rc0, 2026-12-26): `SAGE_BIN=/sage/.venv/bin/sage just test tests/lattices/test_the_stable_line_orbit_row_returns_on_the_coble_lattice.sage tests/lattices/test_the_coble_lattice_otilde_and_otilde_plus_line_rows.sage -m hard_computation --no-time-gates --timeout=3600 -q` passed (`2 passed, 2 deselected in 344.75s (0:05:44)`, calls 16.40s and 327.51s). Re-verified on `origin/main` HEAD `c566dfb90a721c9308e92dad7378e8fdb4327b26` (Sage 11.0.rc0, 2026-12-27) with the same command: passed (`2 passed, 2 deselected in 287.01s (0:04:47)`, calls 16.34s and 269.67s), confirming the `Otilde` and `Otilde+` rows each return 527 primitive isotropic line representatives at index 1 over the 527 nonzero isotropic classes of $A_{T_{Co}}$.

## 2. The double-coset route and the index over the finite class

**Original clause.** *Route: $O(T_{Co})$ has one orbit of primitive isotropic
vectors (c32f8c1374, a computed row). So the $\Gamma$-orbits for
$\Gamma\unlhd O(T_{Co})$ are the double cosets of Dutour Sikirić–Hulek,
arXiv:2302.01679v2, Lemma 3.6, p. 22, with the images of $O(T_{Co})$ and of
$\mathrm{Stab}(v)$ under $\rho$ and $(\rho,\mathrm{sn})$.*

**Route.** `finite_character_quotient().isotropic_line_stabilizer_image` computes
$\rho(\operatorname{Stab}_{O(T_{Co})}(v))$ (respectively its $(\rho,\mathrm{sn})$
image) by #351's certified route, and
`splitting_isometries_from_line_class` realizes the double cosets
$\rho(\Gamma)\backslash\rho(O(T_{Co}))/\rho(\operatorname{Stab}(v))$. The index
over a finite class is the cardinality of that double-coset space; for a kernel
subgroup it is
$[\operatorname{Stab}_{O(q)}(\bar v):\rho(\operatorname{Stab}_{O(T_{Co})}(v))]$.

**Evidence.** The ambient row is the computed one orbit (c32f8c1374); the
instrumented run (`ed571ba9`) returned the line stabilizer images
`([f2], False)` for $\widetilde O$ and `([f2], True)` for $\widetilde O^+$ at
the ambient representative, both from the certified family and neither through
the exact integral fallback. The published page proof
(`research/writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/integral-cusp-lifting.md`,
`thm:coble-zero-cusp-count(2)`) states the index
$46\,998\,591\,897\,600 / 89\,181\,388\,800 = 527$; the library's independent
test `tests/lattices/test_the_stable_line_orbit_row_returns_on_the_coble_lattice.sage`
computes those two orders through the public operations and asserts their
quotient is `527`, with distinct nonzero divided classes for the 527 lines.
The #357 test asserts each row's count equals the number of nonzero isotropic
classes computed from `A_{T_Co}` in the test itself — the index-1-over-every-class
statement — so a row splitting a class with index 2 would fail it.

## 3. #351's hypotheses are checked on `T_Co`

**Original clause.** *#351 supplies the image of $\mathrm{Stab}(v)$. Its
hypotheses must be checked on $T_{Co}$.*

**Route.** #351's route is Zemel, arXiv:1902.08264v2, Cor. 3.6, printed p. 26,
and Prop. 1.10, printed p. 13: the split-signature witness on the hyperbolic
plane and the discriminant surjectivity on its complement. On `T_Co` the
representative is a computed vector (the negated `U(2)` partner `fp`, so the
own-label lookup is empty), and the vector-itself construction — the Bézout
partner, the plane, and the complement from the Gram matrix — supplies both.

**Evidence.** The instrumented run (`ed571ba9`) checked, on the representative
`[0, 0, -1, 0, …, 0]`: split-signature witness `True` in 46.9 s, complement
discriminant surjectivity `True` in 29.3 s, nonzero divided class, and both
stabilizer images returned; rank 11, no `U` summand, no failed check, 2080.3 s
total (ambient stage 685.9 s), 777 MiB peak tree RSS. No repair was needed, so
no exception to #351's hypotheses was introduced. The current #357 test's
docstring states that the witness supplies the stabilizer image and neither
row falls through to the exact integral route; the re-run in item 1 executes
that route on the current tree.

## 4. Each count is compared with the page proof, not asserted from the page

**Original clause.** *Each count is compared with the page-proof value of
research `sec-cusp-lifting` (a mismatch is filed on research the same day), and
it is not asserted from the page.*

**Evidence.** The page proof
(`research/writing/coble/lattices-and-moduli/the-heegner-line-and-the-coble-arithmetic-group/integral-cusp-lifting.md`,
`sec-cusp-lifting`, `thm:coble-zero-cusp-count`) gives 527 lines for each of
$\widetilde O(T_{Co})$ and $\widetilde O^+(T_{Co})$, index 1 over each nonzero
isotropic class, and it now cites this computation record at `4533f0fdbe`. Both
computed rows are 527 (`abd795b5`, re-run in item 1); the comparison is recorded
in `4533f0fdbe`'s commit body, and the current test derives its expectation from
the lattice's discriminant form rather than typing the page's number. There was
no mismatch, so nothing was filed on research. The two card-count assertions
that had typed `527` were removed at `4533f0fdbe` for that reason.

## 5. The missing acceptance and closure checklist is restored

**Reopening condition.** *The issue has no acceptance or closure checklist.*

**Evidence.** Every clause of the original body is restated above and ticked in
the issue body under the `## Acceptance Criteria` heading, each followed by its
commit, test or run. That exact heading (with every checkbox ticked) is what the
issue-completion gate requires; the earlier prose heading `## Acceptance and
closure checklist` did not match its heading pattern and caused the repeated
reopenings with no substantive objection. This file is the durable copy; the
issue body is the record consulted at closure. No acceptance clause was dropped
or weakened, and none was ticked before its work and evidence existed.
