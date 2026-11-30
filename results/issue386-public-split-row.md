# The public plane-orbit call returns the blind plane's two O⁺-orbits (#386)

## What returned

On `L` of signature `(2,2)`, Gram `[[0,0,3,0],[0,0,0,9],[3,0,-6,-5],[0,9,-5,-6]]`,
determinant `729`, and the primitive totally isotropic plane `P = <e1,e2>` of its
first two module generators, in the pinned image (`sage.version 10.10.beta8` at
`/sage/.venv`, source bound at `/repo` from a clone of `main` at `19e8f015`, the
read-only port bound at `/work`):

```
parabolic_completeness_decision()      (True, None)
parabolic stabilizer family            15 generators
generators outside O⁺(L)               0
[chi(O(L)) : chi(O⁺(L))]               2
L.O_plus().isotropic_plane_orbits([P]) 2 orbits, 30.080 s
```

The two returned `IsotropicPlaneOrbit`s realize two planes of `L`; each is
primitive, each has isotropic pairwise-orthogonal generators, each is
`O(L)`-equivalent to `P` by an exhibited integral isometry, and the two are not
`O⁺(L)`-equivalent. The containment the count rests on is the certified family:
15 generators of `Stab_{O(L)}(P)`, all inside `O⁺(L)`, so
`chi(Stab(P)) <= chi(O⁺(L))` and Dutour Sikirić--Hulek, Lemma 3.6, printed p. 22,
gives exactly two `O⁺`-orbits inside `O(L).P`.

The call takes the ambient orbit's representatives as its argument, so no ambient
line row, no ambient plane classification and no seed construction is entered:
the previous public row timed out inside `_isotropic_plane_orbit_representatives`
through the rank-one source, and that route is not on this one.

## Red and repair

`767368d` is the red: `L.O_plus().isotropic_plane_orbits([P])` raised

```
AttributeError: 'OrthogonalCharacterQuotient' object has no attribute '_discriminant_group'
  isotropic_orbits.py:2741 _divided_class_isotropic_plane_orbits
  isotropic_orbits.py:2301 _DividedClassPlaneOrbitDecomposition.__init__
  orthogonal_quotients.py _im_rho_engine_and_section
```

A sign-only character kernel has `_has_discriminant` false and so no
`_discriminant_group`; the divided-class decomposition is built for quotients
that carry one, and the spinor factor is not visible in a divided-class set.
The repair routes a quotient without a discriminant factor to the plane's own
stabilizer, where the joint character `(rho, sn)` is the group being counted:
`_PlaneStabilizerOrbitDecomposition` asks
`orthogonal_quotients._plane_orbit_from_odd_stabilizer`, which is the
containment-gated split (witness, then the certified parabolic family, then the
exact stabilizer, with the named refusal when a two-orbit answer would rest on
an uncertified family).

## Not done

* No genuine undecided-containment input was reached, so the refusal clause was
  not executed: on `P` the parabolic is certified complete and every generator
  is in `O⁺(L)`. The refusal path in the new branch (named `ValueError` when the
  stabilizer route returns `None`) and the `NotImplementedError` inside
  `_plane_orbit_from_odd_stabilizer` remain unexercised by a real specimen.
* The other four tests of `tests/lattices/test_oplus_plane_orbit_split.sage`
  were not rerun in this turn; only the two in
  `results/issue386-public-plane-orbit-green.log` were.
* The repository pytest collector still cannot run here (no `qc_sage_session`
  binding); execution used a direct function driver.
