# The Enriques line stabilizer at both published representatives: the public call returns, and its image is the published one

The consumer result this unit is read by is the issue's:

    INDUCTION.line_automorphism_generators(N, e)     # sage-indefinite-port, isotropic_induction.py:1322

on `N = U + U(2) + E8(-2)` (Gram from the port fixture
`tests/fixtures/unpolarized_enriques.json`, `det 1024`, signature `(2, 10)`) at
Dutour Sikirić–Hulek's two line representatives of §3.6, `I_1_1 = Z e1`
(`e1` from `U`) and `I_1_2 = Z e3` (`e3` from `U(2)`).

## What the call does now

Measured on the pinned image (`~/sage-image/run.sh`, Sage 11.0.beta5), port tree
at `fcf209b7` (1685 commits past the `991b88b0` the record calls paused — the
port on this host is **not** at that commit), this repository at `f2c519c16ff5`.
Exact command:

    EXTRA_BINDS="<port>/repo:/portrepo" ~/sage-image/run.sh /bin/sh -c \
      'export PYTHONPATH=/host/repo/src:/portrepo/src REPO=/host/repo PORTREPO=/portrepo CAP=300;
       /sage/.venv/bin/python3 /host/repo/results/issue18-line-stabilizer-public-call.py'

```
[t=    0.9s] N: rank 12 sig (2, 10)
[t=    0.9s] I_1_2 (Z e3 (from U(2))): calling INDUCTION.line_automorphism_generators, cap 300s
[t=    5.2s] I_1_2: returned 29 gens in 4.3s
I_1_2: 29 gens; gram-bad 0; dets [-1, 1]; line images [(0, 0, -1, 0, ...), (0, 0, 1, 0, ...)]
[t=    5.2s] I_1_1 (Z e1 (from U)): calling INDUCTION.line_automorphism_generators, cap 300s
[t=   64.4s] I_1_1: returned 216 gens in 59.2s
I_1_1: 216 gens; gram-bad 0; dets [-1, 1]; line images [(-1, 0, ...), (1, 0, ...)]
PROBE_DONE
```

Both families are read off the lattice, not assumed: every returned isometry's
row matrix `M` (row `i` = coordinates of the image of the `i`-th basis vector)
satisfies `M G M^T = G` exactly (0 bad of 216 and of 29), every determinant is
`+-1`, and every one carries the marked line to `+-e` — the setwise stabilizer,
not the pointwise one, with `-1` on the line attained in both families.

So the symptom the earlier record states — `INDUCTION` at `I_1_1` capping at
2400 s with 1430 MiB and never returning (`repro_marked_stabilizer.log`) — **is
gone at the current port tree**. Nothing in this repository changed to bring it
back, and nothing was changed here to chase it: no red can honestly be written
for a call that already returns in 59.2 s with the right invariants.

## Completeness, decided by the published index

`rho` is the discriminant reduction `O(N) -> O(q_N)`, `|O(q_N)| = 46998591897600`
= `2^21 3^5 5^2 7 17 31` (fixture `discriminant_image.O_qN_order`, sourced to
Dutour Sikirić–Hulek arXiv:2302.01679 lines 332–336 and 481). The port's own
acceptance asserts the index `|O(q_N)| : |rho(Stab)|`, published in the fixture
as `discriminant_stabilizer_index` = 1 at `I_1_1` and 527 at `I_1_2`. Reading
`rho` of the family the public call returns:

    ... results/issue18-line-stabilizer-discriminant-index.py

```
[t=    1.8s] |O(q_N)| = 46998591897600
[t=   60.0s] I_1_1: 216 gens in 58.1s
[t=   70.1s] I_1_1: image order 46998591897600 in 10.2s; index 1 (published 1)
[t=   74.2s] I_1_2: 29 gens in 4.1s
[t=   75.5s] I_1_2: image order 89181388800 in 1.3s; index 527 (published 527)
PROBE2_DONE
```

`46998591897600 / 527 = 89181388800` exactly, and both quotient indices equal
the published values. That is the assertion of
`tests/acceptance/test_isotropic_orbits.sage::test_stabilizer_images_have_dutour_sikiric_hulek_indices[I_1_1]`
and `[I_1_2]`, read at the provider call instead of through
`n.O_plus().stabilizer(sublattice, "setwise").group_generators()`, which is the
path the 726 CPU-second cap in `ci/test_budgets.json` records.

Stated as a qualification, because it is one: an index of 1 says
`rho(<family>) = rho(Stab)`, which is necessary and not by itself the group
equality `<family> = Stab`. The completeness argument is the port's isotropic
induction theorem as recorded in its source — `_stabilizer_generators`
(`isotropic_induction.py:1314`) over
`recursion.isotropic_stabilizer_action`, i.e. the exact integral unipotent basis,
the integral section, the Levi lifts and the finite right-coset Schreier family
over the discriminant image — and what this unit adds is that the call returns
that family at both representatives with the invariants above. No subgroup,
determinant, spinor or discriminant-only substitute is used or claimed.

## What is not established here: case_3 (5 / 10 / 19)

`test_enriques_modular_groups_match_dutour_sikiric_hulek[case_3]`
(`tests/acceptance/test_boundaries.sage:259`, expected `group_order 92897280`
and counts `(5, 10, 19)`) does not go through the line-stabilizer call. It goes
through

    group = _gamma_h(case["face_polarization"])          # Gamma_h^+ = O^+(N) cap pi^-1(pi(O(M,h)))
    image = target.subgroup_on(tuple(g.discriminant_morphism() for g in group.group_generators()))
    assert _counts(group) == (5, 10, 19)

so its witness is `Gamma_h.group_generators()`'s selected Schreier family at
`[O^+(N) : Gamma_h] = 505920`, the object `TRAPS.md` records as exceeding 600
CPU seconds of its budget (firing at 714–726 CPU s, 4373 MiB) and as never
having returned. That family was **not** produced in this session, so 5/10/19 is
**not** re-verified here; the missing witness is named exactly: the
discriminant-image generator family of `Gamma_h` at index 505920, or any
generating family of `Gamma_h` whose images can be counted on the 1024 line
classes, the plane classes and the flag classes.

## Files

- `results/issue18-line-stabilizer-public-call.py` — the public call at both
  representatives, with the integrality / Gram / determinant / marked-line
  checks.
- `results/issue18-line-stabilizer-discriminant-index.py` — `rho` of those
  families and the two published indices.

Both are run as above; they are not part of the pytest gate, and both read the
port at whatever tree is bound at `/portrepo`.
