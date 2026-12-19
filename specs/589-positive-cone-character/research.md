# Phase 0 research: positive-cone character allocation completion

## Preserve the Lorentzian public repair

**Decision**: Reuse `67c96ef3ebd942d06262f7f63da50ff7ecf6696d` and both original U tests. Preserve the finite signature guard, Boolean preservation, multiplicative component character and independent GHS real-spinor-norm values.

**Rationale**: Original `Cardinalities.parent_class.one` was wrong; the delivered code instead uses finiteness and integers without removing the `(1,n)` guard. The two focused commands are the existing Sage selectors `sage-pytest-focus ...::test_positive_cone_character_and_real_spinor_norm_are_independent_computations` and `...::test_the_component_character_is_multiplicative_and_cuts_out_the_cone_subgroup`, not the unavailable delegated `test-file` wrapper. On U, exchange in `e+f` has cone value False and real-spinor value −1, preservation in `e-f` has True and 1, and their product is −id with determinant 1 but nontrivial cone character. These test public mathematics, not only implementation symbols.

**Alternatives considered**: Weakening tests, removing guard, hiding engine errors or duplicating code are rejected as contrary or unnecessary.

## Separate type-IV Coble semantics

**Decision**: Use GHS real-spinor-norm kernel and #286's discriminant/orbit acceptance, not a two-component cone action on signature (2,9).

**Rationale**: GHS arXiv:0810.1614 §1 eq. (2) defines O+ via reflection factor −(v,v)/2; Oguiso–Yu arXiv:1807.09452v3 §5 has distinct Lorentzian cone stabilizers. The type-IV positive-vector locus retracts to S1 and is connected. The integral norm-2 reflection fixes its discriminant class and has nontrivial real-spinor sign, despite no nontrivial component-permutation character on that locus.

**Alternatives considered**: Treating negative reflections as separating connected components, or using U tests to certify Coble, is mathematically rejected. #286 is not closed or claimed by this plan.

## Restore Authority and checklist via established native route

**Decision**: Use the #588 Authority convention and #357 issue/durable checklist. Ordinary allocator re-evaluation precedes an exact combined T001, with the actual next-open/no-open result retained and closed #288 verified separately through its Authority and terminal evidence.

**Rationale**: Empty Authority input caused the original allocator refusal and the then-unchecked checklist independently blocked closure. Both the checklist and closure are now completed external providers; the durable copy remains unfinished. The existing native graph supplies independent planning, execution, audit and delivery. Since the ordinary allocator selects only open work, its actual output cannot be represented as a fresh decision for closed #288; any mismatch with the sealed #288-specific expectation goes to native commission reconciliation rather than a synthetic result. Combined T001 avoids prerequisite and exact-scope binding failures seen in discarded two-task plans.

**Alternatives considered**: Authority-only or custom ready result, scheduler/authentication service, reopening a closed issue to manufacture allocator output, T001→T002 rebinding and premature checklist assertions are rejected. Final checklist has only original acceptance clauses decidable at landing; review/publication and closure-state verification remain native stages.

No unresolved clarification remains and no runtime/performance/retry/hardening research was created.
