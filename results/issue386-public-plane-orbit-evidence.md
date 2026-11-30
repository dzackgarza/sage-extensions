# The public plane row on the blind-spinor specimen (#386)

## Verdict

The certified split at the named plane is real, but the requested global two-plane return is not established and cannot be the complete row for this lattice. A second primitive totally isotropic plane lies in a different `O(L)`-orbit. The literal public call also remains unfinished: it timed out in the ambient rank-one classification before reaching the O-plus split.

This is not issue acceptance and does not close the proved-split or undecided-containment clauses.

## What was measured

The mathematical computations ran in the pinned Sage 11.0.beta5 image. The source was an archive of fetched `main` at `e1e5110d292ff71706fb9e912629a8f1ef58c0fd`, with its resolved commit recorded in `src/sage_extensions/source_revision`; the read-only port was bound at `/work` and `/repo/src` was first on `sys.path`.

On the exact `_BLIND_WITNESS` lattice and `P = <e1,e2>`, the existing certified operations returned:

```
parabolic_completeness_decision()       (True, None)
certified stabilizing generators        15
certified generators outside O+(L)      []
plane_odd_character_witness(P)          None
finite_character_quotient().index()     2
splitting character images              [(1), (-1)]
_plane_orbit_from_odd_stabilizer(...)   2 planes, 29.244 s
```

The actual finite split is therefore computed, not inferred from the failed cheap witness. It is two lifts with the two character signs, and the two planes have registered transports from `P`. This direct detector result is not a public row result.

The literal public call was then made with no setup call to the ambient row:

```
lattice.O_plus().isotropic_orbit_representatives(2)
```

It did not return within 360 seconds. A separate profile trace had not reached `_plane_orbit_from_odd_stabilizer`, `plane_odd_character_witness`, `parabolic_completeness_decision`, or `quotient.index()`: it was still inside the ambient `O(L).isotropic_orbit_representatives(2)` source. Its rank-one source did not return within 180 seconds. Profiling located 129 pointed-isometry decisions and ten integral-lift enumerations in that source. The cap is implementation evidence only, not mathematical undecidability.

## The global exactly-two assertion is false

Let

```
Q = <e1 + 2 e2, 9 e1 - 6 e2 + e3>.
```

Its two generating vectors have square zero and pair to zero, and its six two-by-two minors are `9, -6, 1, 18, -12, 2`, whose gcd is one. Thus Q is a primitive totally isotropic plane in the same lattice. The public plane-equivalence operation, after the regression below is repaired, decides both directions exactly:

```
O(L).isotropic_equivalence_witness(P, Q)  -> None
O(L).isotropic_equivalence_witness(Q, P)  -> None
O+(L).isotropic_equivalence_witness(P, Q) -> None
```

The two flag invariants agree, including rank, ambient discriminant, zero-rank reduction, and the denominator prime 3, so the `None` answers are not merely failures of the cheap witness or of the prefilter. P and Q are distinct ambient plane classes. Consequently a correct global `lattice.O_plus().isotropic_orbit_representatives(2)` cannot return exactly two planes both equivalent to P; it must also cover the class of Q. This is the precise reason the stipulated global public assertion was not added.

## Red regression, repair, and unchanged rerun

The added public-path regression constructs P and Q and asserts their primitive/isotropic properties and the two exact non-equivalence decisions. At red commit `2a1ed2d893c4f8e5febeb2f569195640e1a8969b`, based on `e1e5110`, it failed before the decision:

```
ValueError: matrix is immutable; please change a copy instead
  ... _engine_block_general_linear_row_actions
  ... block_diagonal_matrix(blocks)
```

The certified detector passed unchanged in 0.892 seconds. `results/issue386-public-path-red.log` is the complete driver output.

The repair is the one-line tensor-adapter change:

```
block_diagonal_matrix(blocks, subdivide=False)
```

The same test functions, unchanged, then passed:

```
PASSED test_a_plane_with_no_exhibited_odd_element_is_two_o_plus_orbits 0.880s
PASSED test_the_blind_lattice_has_another_ambient_plane_orbit 1.297s
```

The four controls in `test_the_plane_split_is_a_double_coset.sage` also passed: the index-two real-spinor character, the integral odd stabilizer, the public O-plus count on the two small specimens, and the determinant-one/non-spinor-negative case. See `results/issue386-public-path-green.log` and `results/issue386-spinor-controls-green.log`.

The repository test-lint module reports one existing finding, `TL10` at line 136 (`len(family)`), in the original file. That unrelated line was not changed; the new test adds no finding. The log is retained as `results/issue386-test-lint.log`. The run used direct function drivers because the container has no `qc_sage_session` binding; the repository pytest collector was not run.

## Remaining public clauses

* A complete, returning global plane row on `_BLIND_WITNESS` remains unmeasured beyond the timeout. It must include the distinct Q class, so the requested exactly-two global acceptance needs correction before it can be certified.
* Actual representatives and transports for the two O-plus orbits over P were obtained through the existing split operation, but not through a returning global public row.
* No genuine public undecided-containment input was reached. On P the complete parabolic certifies containment; on the companion small spinor controls an odd stabilizer proves one orbit. No refusal was fabricated, no proof was mocked or disabled, and the refusal clause remains open.
