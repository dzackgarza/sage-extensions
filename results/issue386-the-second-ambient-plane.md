# The second ambient plane of the blind-spinor lattice is one O⁺-orbit (#386)

## Verdict

On `L` with Gram `[[0,0,3,0],[0,0,0,9],[3,0,-6,-5],[0,9,-5,-6]]` the plane
`Q = <e1 + 2 e2, 9 e1 - 6 e2 + e3>` is primitive and totally isotropic, is not
`O(L)`-equivalent to `P = <e1, e2>`, and its full integral stabilizer meets the odd
coset of `O(L)/O⁺(L)`. So `chi(Stab_{O(L)}(Q))` is **not** contained in `chi(O⁺(L))`,
the double cosets of Dutour Sikirić--Hulek, Lemma 3.6, printed p. 22, are **one**, and
the public call returns **one** `O⁺`-orbit for `O(L).Q` against **two** for `O(L).P`.
Both counts are read from the real-spinor character on full stabilizer families, never
from a determinant and never from a failed witness search.

No red exists on `main` 6c2f8f9: the public call already answers `Q` correctly. The
change is a contract test on a specimen that distinguishes the two outcomes of the
same code path, and the reason is in the commit body.

## Measured

Pinned image, Sage `10.10.beta8` (`/sage/.venv/bin/python`), tree fetched from `main`
`6c2f8f9e394f6a777594d525731d27e7414f7302`, bound at `/repo` with
`sys.path[0] = /repo/src` and the read-only port at `/work`. Driver
`results/issue386-the-second-ambient-plane-probe.py`; complete output
`results/issue386-the-second-ambient-plane.log`.

```
quotient index of chi(O+) in chi(O(L)) 2   spinor kernel True  determinant kernel False  discriminant factor False
P parabolic_completeness_decision (True, None)          Q parabolic_completeness_decision (True, None)
P plane_odd_character_witness     None                  Q plane_odd_character_witness  det 1, sn_RR -1, stabilizes both ways, in O+ False
P direct _plane_orbit_from_odd_stabilizer 2             Q direct _plane_orbit_from_odd_stabilizer 1
P certified 15 / marked 10 / exact 15, outside O+ 0,0,0  Q certified 18 / marked 16 / exact 18, outside O+ 1,2,1
P |chi(marked)| 1 = |chi(exact)| 1                      Q |chi(marked)| 2 = |chi(exact)| 2  (inclusion both ways true)
P splittings certified/marked/exact 2 / 2 / 2           Q splittings certified/marked/exact 1 / 1 / 1
public isotropic_plane_orbits([Q]) 1                    public isotropic_plane_orbits([P]) 2
public isotropic_plane_orbits([P, Q]) 3, ambient classes [[P], [P], [Q]], no pairwise O+ witness
```

## 1. The plane, and its parabolic decision

`Q`'s two generators have square zero and pair to zero, its six `2 x 2` minors are
`9, -6, 1, -12, 2, 0` (largest common divisor `1`), and `is_primitive()` is `True`; its
coordinates are `(1,2,0,0)` and `(0,9,-6,1)`. `P^perp / P` has rank `0` for both
planes, so `parabolic_completeness_decision()` is `(True, None)` for both: the block
construction of Dutour Sikirić--Hulek, Theorem 4.9, printed pp. 33--34, is certified
complete here. The value was evaluated, not forced; the same call returns `False` with
an obstruction on the indefinite-quotient specimen `U + U + U`.

`Q` is a distinct `O(L)`-orbit: `P`'s divided class set is
`('0', '[2]', '[3]', '[2] + 3*[3]')` and `Q`'s is
`('0', '[2] + 6*[3]', '-18*[0] + 9*[1] + 31*[2] + 105*[3]', '-18*[0] + 9*[1] + 34*[2] + 123*[3]')`,
an `O(L)`-invariant computed from the lattice. The two integral transporter directions
also return `None`, but the class sets are what carry the distinctness.

## 2. The full stabilizer and its real-spinor parity

The raw marked construction `L.Aut().isotropic_stabilizer_generators(Q)`, documented as
generators of the full stabilizer of the marked isotropic object, returns 16
generators; the certified parabolic returns 18, and
`exact_isotropic_stabilizer_generators(Q)` returns those same 18. Every generator of
both families is an integral isometry (`g in L.Aut()`), stabilises `Q` in **both**
directions (`Q.stabilizes(g) is True`, which asks `g` and `g^{-1}`), and its parity is
the real-spinor character `sn_RR` read through
`O⁺ = ker(sn_RR)`:

```
Q marked   (det, real sn one, in O+, stabilizes): 16 rows, 14 x (1, True, True, True), 2 x (1, False, False, True)
Q certified(det, real sn one, in O+, stabilizes): 18 rows, 17 x (1, True, True, True), 1 x (1, False, False, True)
```

Every determinant is `1`. The elements outside `O⁺` are therefore not found by a
determinant: `O⁺` is the real-spinor kernel, and determinant one is not `O⁺`.

That the raw marked family is the full `H` here is a statement about the finite
character image, computed from actual quotient data and not from a supplied subset:
with `chi = (rho, sn_RR)` and `chi(O(L))` the quotient's own image,

```
Q  |chi(marked)| 2   |chi(certified)| 2   chi(marked) <= chi(certified) True   chi(certified) <= chi(marked) True
Q  marked images inside chi(O+)  [T,T,T,F,T,T,T,T,T,T,T,T,T,T,T,F]
```

The certified family is `chi(H)` by the certificate, and the marked family's image
equals it, so the marked family's image is `chi(H)` as well. `|chi(H)| = 2` and
`[chi(O(L)) : chi(O⁺)] = 2`, so `chi(H) chi(O⁺) = chi(O(L))`.

## 3. The DSH splitting and the public call

`chi(H)` meets both cosets, so `O(L).Q` is one `O⁺`-orbit by Lemma 3.6 as the issue and
the existing code state it, and the finite double-coset walk agrees for all three
families: `splitting_isometries` returns `1` from the certified family, from the marked
family and from the exact family. `L.O_plus().isotropic_plane_orbits([Q])` returns
`1`, its representative is primitive and `O(L)`-equivalent to `Q`. The `P` control is
unchanged at `2`, and the row over both ambient classes is `3 = 2 + 1` with the
ambient classes of the three representatives `[P], [P], [Q]` and no pairwise `O⁺`
witness.

## 4. The uncertainty branch, not claimed

`_plane_orbit_from_odd_stabilizer` raises `NotImplementedError` when
`len(splittings) > 1 and not certified`. No input measured here reaches it: `Q`'s
parabolic is certified, and on the uncertified plane of `U + U + U` the marked family
supplies an exhibited odd element, so the double cosets are one. The branch was not
manufactured by blocking a proof and no test-only flag was introduced.

Two things about it are established by reading the source at `6c2f8f9`, not by
measurement. First, after `44c39e8` the family the branch refuses over is
`exact_isotropic_stabilizer_generators(P)`, whose contract is an exact `chi(H)` image
and whose fallback is the marked construction whose image is exact on `Q` above.
Second, therefore, a `len(splittings) > 1` reached there would be a *computed*
two-class answer: the message's premise, that the family used is not certified to be
all of `H`, is contradicted by the operation that supplied it, and the raise would
discard a proved split rather than report an undecided containment. Which of the two
holds turns on whether that operation keeps its contract, and that is not a question
this specimen decides. No change is made: a relaxation without a measured case is the
`#386` defect in the other direction, and the issue asks for a correctness proof or a
named undecided case before the semantic condition is touched.

The undecided-containment refusal that does exist in the public channel is the
`ValueError` of `_PlaneStabilizerOrbitDecomposition.orbits` when
`_plane_orbit_from_odd_stabilizer` returns `None`; it is reached by a blind witness at
a character index other than two, and it was not exercised here because every plane
measured has index exactly two. The refusal clause of the issue therefore stays open,
with no fabricated specimen.

## What ran, and what did not

Ran, inside the pinned image, each well under ten minutes:

```
EXTRA_BINDS=<clone>:/repo <port>:/work ~/sage-image/run.sh /sage/.venv/bin/python \
  /repo/results/issue386-the-second-ambient-plane-probe.py                                  # 53.8 s, exit 0
EXTRA_BINDS=... /sage/.venv/bin/python /repo/.scratch/q386-drive-tests.py                   # 48.9 s, exit 0
EXTRA_BINDS=... bash -c 'cd /repo && PYTHONPATH=/repo/src:/work/src /sage/.venv/bin/python \
  -m sage_extensions.testing.test_lint /repo/tests/lattices/test_oplus_plane_orbit_split.sage'
```

The five test functions driven: the two new ones, and the unchanged
`test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits` (positive certified
`P` control), `test_the_marked_stabilizer_family_decides_a_plane_without_a_parabolic_certificate`
and `test_the_exact_plane_stabilizer_family_survives_an_indefinite_quotient` (`U+U+U`
controls). Output: `results/issue386-the-second-ambient-plane-green.log`.

The test-lint finding set is the file's own at `main`: eight findings at lines
136, 176, 185, 218, 221, 251, 254, 256 before the change and at 136, 176, 185, 312,
315, 345, 348, 350 after it, the same eight descriptions -- the added lines add none.
`results/issue386-the-second-ambient-plane-lint-baseline.log` is the pristine copy of
the file (`git show 6c2f8f9:tests/lattices/test_oplus_plane_orbit_split.sage`),
`results/issue386-the-second-ambient-plane-lint.log` the changed one.

Not run: the repository's pytest collector (no `qc_sage_session` binding in this
container) and the full suite (out of scope by brief). The `T_En` and `T_Co` card rows
were measured through the repaired public API at `44c39e8`; no source file is touched
here, so nothing about them changes, and they were not re-run. `TRAPS.md` was not read
this turn; `AGENTS.md` section 7 and its Tests and Completion sections, the `justfile`,
`README.md` and the `CONTRIBUTING.md` head were. The only source cited is
D. Dutour Sikirić and K. Hulek, arXiv:2302.01679v2, Lemma 3.6, printed p. 22, as the
issue and the existing code state it; the paper was not read this turn.
