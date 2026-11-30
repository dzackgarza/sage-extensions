# The exact plane stabilizer family where the parabolic certifies nothing (#386)

## The two obligations at the fallback

`exact_isotropic_stabilizer_generators` has the contract "elements of
`H = Stab_{O(L)}(representative)` whose image `chi(H)` is exact", and it reaches
`H` by three routes:

* the parabolic certificate, where `certified_parabolic_generators` returns the
  family the three computed indices of Dutour Sikirić--Hulek, Theorem 4.9,
  printed pp. 33--34, establish to be all of `H`;
* the exhibited parabolic family, retained when its image `lower` equals the
  class stabilizer `upper`, which forces `chi(H) = lower`;
* the marked-lattice stabilizer construction
  `ambient.isotropic_stabilizer_generators`, which is the full setwise
  stabilizer of the marked isotropic object.

The third route was unreachable: before it, the code read
`representative.parabolic_stabilizer_generators()`, and on a plane whose
quotient `P^perp / P` is indefinite that construction asserts
(`isotropic_parabolics.py:5267`, `levi_quotient_image_lifts`). So on every such
plane the operation raised a bare `AssertionError` instead of falling back.

## Specimen

`L = U + U + U`, Gram `[[0,1,0,0,0,0],[1,0,0,0,0,0],[0,0,0,1,0,0],[0,0,1,0,0,0],[0,0,0,0,0,1],[0,0,0,0,1,0]]`,
signature `(3,3)`, and `P = <e1, e2>` of its first hyperbolic plane: primitive,
totally isotropic, not maximal. `parabolic_completeness_decision()` is
`(False, "the quotient of this plane is not definite")` -- an absent certificate,
not a family that fails to generate.

```
exact_isotropic_stabilizer_generators(P)   10 generators, equal to the marked family
marked isotropic_stabilizer_generators(P)  10 generators
generators outside O^+(L)                  4, each stabilizing P
splitting_isometries(family)               1
L.O_plus().isotropic_plane_orbits([P])     1 orbit
```

So containment is *decided* here, negatively: an exhibited odd element of the
full integral stabilizer lies outside `O^+(L)`, `chi(H)` is not contained in
`chi(O^+)`, and the double cosets of Dutour Sikirić--Hulek, Lemma 3.6, printed
p. 22, are one. The one-class answer agrees with the cheap witness on this plane,
but it is read from the full family, not from the witness.

## What is not done

* No plane was found where the cheap witness search is blind *and* the parabolic
  certifies nothing, so the branch of `_plane_orbit_from_odd_stabilizer` that
  refuses when `len(splittings) > 1 and not certified` was still not reached by a
  real input. Whether that refusal discards a proved two-class answer stays
  unproved, and no branch was added for it: a positive answer there would need a
  plane of this shape and the marked-family containment, not an argument.
* The flag branch of `exact_isotropic_stabilizer_generators` reads
  `representative.top().parabolic_stabilizer_generators()` unguarded and has the
  same hazard for a flag whose top plane has an indefinite quotient; it was not
  changed, and no specimen for it was measured.
