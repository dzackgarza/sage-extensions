# Tasks: Native prerequisites for the CAS leaves

**Input**: [spec.md](spec.md), [plan.md](plan.md), the existing native owners and their tests.

**Owner**: a separately assigned `sage-extensions` implementer.

**Status**: every implementation task is unchecked and blocked by cas-dsl [T172][core].

## Cross-repository dependencies

| Parent in cas-dsl feature 001 | Children here | Other repository work required |
| --- | --- | --- |
| [T136][parent] | T001–T004 | `lean-categories` [001:T428–T430][formal001] supplies the complete Top@0 API independently of the later scheme clause; separate `lean-cas-dsl-leaves` implementer binds [feature 082][top]; separate cas-dsl implementer runs full T136 |
| [T142][parent] | T005–T008 | `lean-categories` [009:T141–T143][formal009] supplies the complete finite action/adjunction API; separate `lean-cas-dsl-leaves` implementer binds [feature 074][actions]; separate cas-dsl implementer runs full T142 |
| [T143][parent] | T009–T012; T011 children T013–T017 | `lean-categories` [009:T144–T146][formal009] supplies the complete admitted power/quotient/map API; separate `lean-cas-dsl-leaves` implementer binds [feature 075][powers]; separate cas-dsl implementer runs full T143 |

The coordinator must dispatch those separate owner workers, with their owner-local
tasks, rather than asking this worker to leave this repository and implement them.
Every task below requires the core gate. Reproduction and repair of the already declared
native operations use their existing contracts and may proceed while the corresponding
formal API work remains open. The receiving leaf constructor task requires both the
native repair and formal constructor/API child; its map and release tasks require the
corresponding formal children. Any newly discovered missing mathematical notion blocks
the exact work that needs it until its formal owner releases it.
Documentation and task creation satisfy none of the implementation checkboxes.

The [fixed source table](plan.md#fixed-owner-task-sources) pins the actual
formal task-bearing commit `eb5fa42b134265adb02d4068c8aff4699bb658dd` and native
leaf task-bearing commit `9a06953d6333339b2db5cf2293b88c0c07c82f40`. These are
real owner task files; completion and compatible implementation publication
remain required separately. The [exact native control table](plan.md#exact-native-controls-and-focused-selectors)
fixes literal inputs, expected maps/errors, named new cases and command selectors
for every group. Those cases are required acceptance, not optional examples.

## Milestone N1 — Exact native finite topology operations (CAS T136)

**Acceptance**: Complete stored-open/subspace/factor behavior through the actual native public API, with the selected endpoints and all named controls; publish the complete repair to the separate leaf082 implementer.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 1: T001

Paths: tests/topology/test_topological_spaces.sage, tests/topology/test_the_induced_topology_of_a_subspace.sage, :(glob)records/timing/**

- [ ] T001 [US1] Add every exact new [N1 native case](plan.md#n1-controls)
  and extend the named existing continuity case in the two actual topology
  test files. Keep the plain-set source admission case separate from the
  already-topological source which reaches the wrong largest-witness test.
  Use the fixed stored-open tripwire, relabelled chain, empty mono, actual
  nonidentity production factor and nonmonic/incompatible-factor negatives.
  **Check**: record the plain source's actual missing `unstructured_set`
  admission failure separately from the topological source's specified
  missing-empty-open ValueError. The positive factor uses the existing
  `factor_through` operation and checked Top Mor, not a hand-written factor;
  the noncontinuous identity must be explicitly rejected with `check=True`.
  **Depends**: cas-dsl T172; the existing native finite topology/subspace
  contract and selected set mono. The formal release is joined at the leaf.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: each literal `just test-file FILE CASE` command in
  [N1 controls](plan.md#n1-controls), with its distinct baseline obstruction.

### Unit 2: T002, T003, T004

Paths: src/sage_extensions/categories/topological_spaces.py, tests/topology/test_topological_spaces.sage, tests/topology/test_the_induced_topology_of_a_subspace.sage, :(glob)records/timing/**

- [ ] T002 [US1] Repair `_FiniteTopologyData.open_subsets` in
  `src/sage_extensions/categories/topological_spaces.py` to return the actual stored
  opens through their native carrier/subset maps. Reuse the existing family construction;
  do not require ranking or traversal of the entire power object. **Check**: T001's
  open-family controls pass with all labels, empty/full subsets and actual inclusions
  correct. **Depends**: T001. **Supplies**: T136's native finite open-family prerequisite.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/topology/test_topological_spaces.sage` and `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage` in the prepared Sage environment; use the actual affected case while editing.

- [ ] T003 [US1] Complete the declared selected-mono subspace route in
  `src/sage_extensions/categories/topological_spaces.py`. Accept its plain
  owned set source without asking it for a topological engine method; retain
  the existing topological-source case. Replace the `open_witness`/combinations
  rule with distinct inverse images of the actual ambient opens. Preserve
  the actual `(space,inclusion)` result and exact endpoints; establish the
  supplied arrow's injectivity instead of accepting a nonmonic subset map.
  **Check**: both source variants give the fixed three opens. The empty case
  passes; the actual public set-map factor followed by
  `TopologicalSpaces().Mor(...,check=True)` gives the specified nonidentity
  continuous factor and inclusion equation. Checked noncontinuous construction,
  nonmonic admission and incompatible/foreign-endpoint factors are rejected
  at their real owners. **Depends**: T002.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: all five subspace/continuity selectors in
  [N1 controls](plan.md#n1-controls), then both full topology files at T004.

- [ ] T004 [US1] Run the focused native topology suites through their prescribed Sage route,
  repair any regression caused by T002–T003 at its owner, and commit the complete native
  repair. Supply the native commit and exact public API to a separately assigned leaf
  feature 082 implementer. **Check**: both topology test files pass, including selected
  endpoints and actual continuous factors; parent T136 retains all finite limit/colimit,
  nullary, comparison and adjunction assertions in `finite-topology-maps-v0.cas` and all
  three named negative fixtures. **Depends**: T003. **Exit**: native prerequisite complete;
  parent T136 closes only after its full independent CAS acceptance.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/topology/test_topological_spaces.sage` and `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage` in the prepared Sage environment; use the actual affected case while editing.

## Milestone N2 — Free/cofree finite action layout (CAS T142)

**Acceptance**: Both complete finite action/adjunction implementations, actual maps and the private-layout comparison pass their public controls; publish to the separate leaf074 implementer.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 3: T005

Paths: tests/groups/test_group_adjunctions.sage, :(glob)records/timing/**

- [ ] T005 [US2] Add all exact [N2 native cases](plan.md#n2-controls)
  to `tests/groups/test_group_adjunctions.sage`: separate free and cofree
  constructions, separate free-only and cofree-only private-layout comparisons,
  and the retained joint comparison. Use the fixed S3 transpositions, swap and
  literal k values, actual maps, triangles, Hom transposes and naturality.
  **Check**: the two construction selectors reproduce the actual
  `finite_ordered_set(H)` missing-selected-enumeration TypeError in their own
  callers. The free-only selectors construct no cofree object, so T006 is
  decidable before T007. All comparisons retain the same group and public
  maps without weakening `FiniteOrderedSets`.
  **Depends**: cas-dsl T172 and the existing native action/adjunction contract.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: the five literal `just test-file FILE CASE` commands
  in [N2 controls](plan.md#n2-controls).

### Unit 4: T006, T007, T008

Paths: src/sage_extensions/categories/functors/g_sets.py, tests/groups/test_group_adjunctions.sage, tests/groups/test_g_sets_torsor_archive.sage, :(glob)records/timing/**

- [ ] T006 [US2] Repair `FreeGSetFunctor._apply_object` and its induced-map
  path in `src/sage_extensions/categories/functors/g_sets.py` using the
  existing private finite point layout and comparison to U(G). Keep the
  selected free action, actual product carrier and map action.
  **Check**: the free construction and free-only layout comparison pass on
  all 12 points, including the action, unit/counit, both transpose round trips,
  triangles and nonidentity swap-map naturality. Neither selector constructs
  the cofree adjunction. **Depends**: T005. **Supplies**: cas-dsl T142's
  native free-action prerequisite.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage test_s3_free_action_without_public_order`
  and `just test-file tests/groups/test_group_adjunctions.sage test_free_private_layout_comparison_preserves_public_maps`.
  The joint comparison and full files are T008's complete-unit gate.

- [ ] T007 [US2] Repair `CofreeGSetFunctor.__init__` and its induced-map
  path in `src/sage_extensions/categories/functors/g_sets.py` with the same
  private-layout discipline. Reuse the actual function object, evaluation
  and postcomposition, preserving the left-action convention and endpoints.
  **Check**: the independent cofree construction and cofree-layout comparison
  pass on all 64 points, with evaluation at all six group elements, both
  transpose round trips, triangles and nonidentity map naturality.
  **Depends**: T006. No second action or adjunction implementation is added.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage test_s3_cofree_action_without_public_order`
  and `just test-file tests/groups/test_group_adjunctions.sage test_cofree_private_layout_comparison_preserves_public_maps`.
  T008 retains the joint comparison and full affected files.

- [ ] T008 [US2] Extend/run the existing native group-adjunction suites for both actual
  adjunctions' Hom-transpose round trips, triangles and naturality, and commit the
  complete repair. Use `tests/groups/test_group_adjunctions.sage` and the affected
  `tests/groups/test_g_sets_torsor_archive.sage` public paths. **Check**: real S3 point
  and arrow evaluations pass, not merely orders/cardinalities; selected F/C values and
  carrier comparisons remain usable. Supply the commit to a separate leaf feature 074
  implementer. **Depends**: T007. Parent T142 still requires its unchanged restriction,
  transporter, orbit/fixed and finite-diagram fixtures and both named negatives.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage` and `just test-file tests/groups/test_g_sets_torsor_archive.sage` in the prepared Sage environment; use the actual affected case while editing.

## Milestone N3 — Admitted quotient-module powers (CAS T143)

**Acceptance**: The owner zero predicate and all selected native power quotients/maps and continuations pass on the original admitted carriers; publish to the separate leaf075 implementer.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 5: T009

Paths: tests/modules/test_powers.sage, :(glob)records/timing/**

- [ ] T009 [US3] Add all original six [N3 integration cases](plan.md#n3-controls)
  and the separate [producer selectors](plan.md#independent-zero-predicate-and-continuation-selectors)
  to `tests/modules/test_powers.sage`, preserving its original finite-free and
  cyclic cases. Keep the actual quotient-ring parents with ideals1,2,4, the
  admitted adic shear cokernel, represented PID/field and restricted-scalars
  preservation cases, exact selected covers/maps and both checked negatives.
  **Check**: reproduce the actual missing public `is_zero` call on the
  admitted quotient at `_presented_degree_power`, retaining its exact
  exception/stack. Each other selector records its own actual result against
  the fixed oracle; existing correct continuations are not falsely labelled
  defective. A whole-file nonzero exit is insufficient.
  **Depends**: cas-dsl T172 and the existing declared native contracts.
  Reproducing the public quotient predicate does not wait for the complete
  Modules@1 formal release; the formal API is joined at the receiving leaf.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: every literal `just test-file FILE CASE` in the two
  N3 tables. Use the existing governed failing-regression checkpoint before
  the repairs; this task does not mark any later implementation complete.

### Unit 6: T010, T013, T014, T015, T016, T017, T011, T012

Paths: src/sage_extensions/categories/modules/pure/modules.py, src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py, src/sage_extensions/categories/modules/powers.py, src/sage_extensions/categories/modules/module_morphisms/module_morphisms.py, src/sage_extensions/categories/functors/free_algebras.py, src/sage_extensions/categories/functors/core.py, src/sage_extensions/categories/algebras/framed_free_algebras.py, src/sage_extensions/categories/algebras/free_algebras.py, src/sage_extensions/categories/algebras/algebras.py, tests/modules/test_powers.sage, :(glob)records/timing/**


This coupled native unit retains the original full-file commit/push gate: its
regression file contains the whole continuation family. Each child below has
a complete public result and independently executable selector before its
consumers. Passing one selector does not bypass the final native gate or mark
an unfinished sibling complete. T011 is the full original closure, not a
substitute for those actual receiving task IDs.

- [ ] T010 [US3] Supply `is_zero` on the public
  `ModulesWithChosenFinitePresentation.ParentMethods` in
  `src/sage_extensions/categories/modules/pure/modules.py`. This is the
  category admitted by the power caller and quotient-ring self-module placement.
  Use the selected finite generators, public zero and existing conjunction/
  equality semantics, preserving unresolved propositions. Keep the original
  module, ring, presentation and maps; do not force a represented refinement
  or add a powers-local substitute. Preserve the existing powers.py caller's
  public `is_zero() is True` branch; an undecided result must not be coerced to
  False or caught as a missing-method-as-nonzero substitute. The original
  M1/M2/M4 degree-power acceptance remains fully required at T015 and T011.
  **Check**: the four independent predicate selectors give M1/M2/M4=True/False/False;
  the actual adic shear's generator equalities and direct public fallback remain
  Unknown and reject Boolean coercion; ordinary represented PID/field and
  restricted-scalars answers remain correct. The nonzero QQ-as-ZZ restriction
  must not require a finite ZZ generating family. **Depends**: T009.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: the four exact T010 CASE commands in
  [independent selectors](plan.md#independent-zero-predicate-and-continuation-selectors);
  no later degree-map construction is needed to decide this public interface.

- [ ] T013 [US3] Complete the selected symmetric quotient/cover contract at
  `algebras/framed_free_algebras.py:_symmetric_algebra_of`,
  `algebras/free_algebras.py:_symmetric_algebra_on` /
  `_finitely_presented_algebra_from_data`, and
  `algebras/algebras.py:algebra_presentation_morphism`.
  Preserve the source module's actual framing source as the free cover, the
  selected relation family, original coefficient ring and chosen projection.
  Existing correct cached construction is retained; the public regression
  identifies any demonstrated endpoint repair at these actual owners.
  **Check**: the fixed cover-only selector preserves all literal endpoints,
  projection values and 4a=0/2a≠0, without calling the later unit/map/degree
  continuations. **Depends**: T010.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage test_symmetric_selected_cover_projection_without_later_maps`.

- [ ] T014 [US3] Complete the common symmetric-algebra morphism/unit and Hom
  transpose contract in `functors/free_algebras.py:_ModuleAlgebraFunctor` /
  `_ModuleAlgebraAdjunction` and the existing `functors/core.py:Adjunction`
  derivation. Use the actual public generator images, selected F/U values,
  unit and counit; do not add an alternative extension evaluator.
  **Check**: the separate algebra-level selector proves pi4=F(q4), unit
  naturality, the fixed f/g image and composition equations, and both
  zero/nonzero transposes. It constructs no degree-two module inclusion or
  symmetric/divided power map, so T016 is not a prerequisite.
  **Depends**: T013.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage test_symmetric_functor_unit_and_transposes_before_degree_maps`.

- [ ] T015 [US3] Complete the homogeneous relation-quotient contract at
  `modules/powers.py:_presented_degree_power`, `_symmetric_relations`,
  `_divided_relations`, `_divided_square` and the separate selected tensor
  owner `modules/pure/modules.py:_module_tensor_product_with_data`.
  Consume T010's actual public predicate and the existing selected-presentation
  constructor. Preserve the original module and exact quotient/projection.
  **Check**: run the independent selector's fixed public r:C1→C0 and q:C0→P
  endpoint/identity equations, q(e_z)=P.module_generator(z), every original
  relation image and q(r(e_j))=0. The exact task-owned table below fixes symmetric
  images2e, both/all tensor-factor images2e, and divided images(4,4),
  (6,12,8),(8,24,32,16),(8,16) times the original free-cover generator.
  Check actual quotient-generator annihilation and nonannihilation alongside
  all M1/M2/M4 orders. Symmetric/exterior/divided degree0 is literally the
  regular module; tensor degree0 is its actual structured module with the two
  checked generator comparisons and inverse equations, not a bare-module
  identity assertion. No second cyclic formula, replacement quotient, ambient
  inclusion or induced degree map closes these tests. **Depends**: T010.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage test_cyclic_homogeneous_quotients_before_map_continuations`.

- [ ] T016 [US3] Complete the actual homogeneous inclusion and degree-map/
  product contract in `modules/powers.py:_PowerModuleParentMethods.inclusion`,
  `_power_morphism`, `_divided_square_morphism`,
  `_divided_power_product` and the existing
  `algebras/free_algebras.py:GradedFreeAlgebras.ParentMethods.from_graded_piece`.
  Keep the selected quotient and ambient algebra endpoints from T013–T015.
  **Check**: the two original cyclic symmetric/divided controls have every
  stated red/ins image, identity/composition and inclusion-square equation;
  the actual divided element/product operations have gamma2(2)=4x4 and
  gamma1(1)gamma1(1)=2x2. No symmetric-square or tensor-invariant substitute
  is accepted. **Depends**: T014, T015.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage test_cyclic_symmetric_maps_and_transposes_preserve_selected_quotients`
  and `just test-file tests/modules/test_powers.sage test_cyclic_divided_maps_products_and_reduction_inclusion`.

- [ ] T017 [US3] Complete and preserve checked linear admission in
  `modules/module_morphisms/module_morphisms.py:ModuleMor._element_constructor_`,
  `validate_linearity` and `_check_selected_domain_relations`.
  Keep the existing nonzero-relation rejection at check=True before transport.
  **Check**: retain both original decided-false controls and their exact
  ValueErrors. In the additional independent selector, M2→Γ²M2 sending its
  actual generator to2*x2 is admitted with check=True, has decision True and
  the fixed nonzero image/equations. For the actual adic shear M, the stated
  a↦ga,b↦gb generator map has actual Unknown relation comparisons; its
  unchecked linearity_decision remains a proposition with ask Unknown and
  forbidden Python truth conversion. check=True rejects with the distinct
  `is not known to be`/`its linearity decision is is_linear(` diagnostic,
  not the decided-false relation diagnostic. Use the exact original
  presentation, endpoints and public assignments below; no mock or
  Boolean collapse passes. **Depends**: T013, T015.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage test_nonlinear_divided_square_generator_is_rejected_at_linear_admission`,
  `just test-file tests/modules/test_powers.sage test_nonannihilating_symmetric_extension_is_rejected_at_linear_admission`,
  and `just test-file tests/modules/test_powers.sage test_checked_linear_admission_preserves_admitted_and_unknown_maps`.

- [ ] T011 [US3] Close the entire original selected cover/map/product/admission
  continuation after its complete children T013–T017. Run every original N3
  integration case plus all independent producer/predicate selectors and
  preserve the original finite-free/cyclic tests. **Check**: the actual
  source module, cover, quotient, unit and all map endpoints and equations
  pass together, including both checked negatives. No second polynomial
  evaluator, replacement quotient or hidden carrier conversion supplies a
  result. A failing child returns to its named production owner; this task
  does not absorb an unassigned repair bundle. **Depends**: T013, T014, T015,
  T016, T017. T011's original scope is neither split off nor reduced.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage` in the
  prepared Sage environment, with every named case collected and passing.

- [ ] T012 [US3] Run the complete affected native powers suite through the prescribed Sage
  route and commit the native owner repair. Supply its revision, actual quotient/map
  API and checks to a separate leaf feature 075 implementer. **Check**: no selected
  module, coefficient ring, cover or map endpoint was silently replaced; finite-free
  and integral native continuations pass. **Depends**: T011. Parent T143 remains open
  until `module-powers-v1.cas`, `nonlinear-divided-square.cas` and
  `nonannihilating-symmetric-extension.cas` pass unchanged through the real CAS leaf.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage` in the prepared Sage environment; use the actual affected case while editing.

## Requirement coverage

| Spec requirement | Tasks |
| --- | --- |
| FR-001 | T001, T002, T004 |
| FR-002 | T001, T003, T004 |
| FR-003, FR-004 | T005–T008 |
| FR-005 | T009, T010, T012 |
| FR-006 | T009, T013–T017, full closure T011, release T012 |
| FR-007, FR-008 | All groups; final owner handoffs T004, T008, T012 |

[core]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate
[parent]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md
[top]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/9a06953d6333339b2db5cf2293b88c0c07c82f40/specs/082-topological-spaces/tasks.md
[actions]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/9a06953d6333339b2db5cf2293b88c0c07c82f40/specs/074-group-actions-sets/tasks.md
[powers]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/9a06953d6333339b2db5cf2293b88c0c07c82f40/specs/075-associative-unital-algebras/tasks.md

[formal001]: https://github.com/dzackgarza/lean-categories/blob/eb5fa42b134265adb02d4068c8aff4699bb658dd/specs/001-catalogue-inputs-for-the-cas/tasks.md
[formal005]: https://github.com/dzackgarza/lean-categories/blob/eb5fa42b134265adb02d4068c8aff4699bb658dd/specs/005-catalogue-foundation-and-release/tasks.md
[formal009]: https://github.com/dzackgarza/lean-categories/blob/eb5fa42b134265adb02d4068c8aff4699bb658dd/specs/009-algebraic-category-catalogue/tasks.md

The [checked dependency graph](dependencies.dot) records the exact owner-task prerequisites. The existing Spec Kit task files remain the allocation and completion authority.

### Exact selected relation and projection checks for T015

The acceptance reads the original public owners, rather than constructing a
second quotient of the same order. For each nonzero higher selected power P,
let r=P.presentation(), C=r.codomain(), q=P.presentation_projection().
Require q.domain() is C, q.codomain() is P, C is P.framing_source(),
q is P.framing_morphism(), and all coefficient rings are the actual ZZ.
For every actual chosen label z of C, require
q(C.module_generator(z)) == P.module_generator(z). For every actual chosen
relation label j, assert the stated image r(r.domain().module_generator(j))
inside that same C, and q(r(r.domain().module_generator(j))) == P.zero().
Use the supplied labels and their public coproduct/product components, not a
renumbered presentation, private vector layout or independently constructed
isomorphic quotient. Require P.power_source() is the original M_n and
P.power_degree()==d wherever that higher-power public structure is supplied.

First inspect M_n.presentation() for n=2,4 through the original quotient ring's
chosen ideal generators and framing. Its sole cyclic generator is the original
1, and its selected relation generator maps to n times the selected free
generator. This follows the actual quotient owner's
[chosen ideal-generator presentation][native-ring-foundation]; no invariant-factor
replacement is permitted before the following equations.

| Actual selected P and free-cover generator e | Exact original relation-generator images in C | Actual x=q(e), with independent equations |
| --- | --- | --- |
| M2.symmetric_power(2) and M2.symmetric_power(3); e has the public multiset label containing its source label d times | The sole relation image is 2e: the original relation multiplied by the unique degree d−1 monomial | 2x=0 and x≠0; order2 |
| M2.tensor_power(2); e has the public pair of the two actual factor labels | One relation from each factor; each image is 2e. Read L=P.tensor_factor(0), require L.power_source() is M2 and L.power_degree()==1, require P.tensor_factor(1) is M2, and check each public factor component of the generator label against those actual chosen labels. L is the constructed degree-one module; do not compare it by identity with a newly constructed tensor_power(1) | 2x=0 and x≠0; order2 |
| M2.tensor_power(3); e has its actual nested factor label | The two selected left-factor relation images and the right-factor relation image are each 2e; the actual factors are the previously obtained cached M2.tensor_power(2) and the original M2 | 2x=0 and x≠0; order2 |
| M2.divided_power_module(2) | For the actual coproduct degree j=1,2 and its original relation/complementary-monomial label, the images are respectively 4e,4e | 4x=0 and 2x≠0; order4 |
| M2.divided_power_module(3) | j=1,2,3 gives 6e,12e,8e respectively | 2x=0 and x≠0; order2 |
| M2.divided_power_module(4) | j=1,2,3,4 gives 8e,24e,32e,16e respectively | 8x=0 and 4x≠0; order8 |
| M4.divided_power_module(2) | j=1,2 gives 8e,16e respectively | 8x=0 and 4x≠0; order8 |

The divided relation coefficient is n^j binomial(d,j), from the original
relation n·1 and the native divided product; the displayed integers fix every
relation in these one-generator cases. The expected annihilator is the gcd of
those displayed coefficients, while each nonannihilation is checked on the
actual quotient x. The tensor presentation comes from the separate
[pure module tensor owner][native-modules], one factor relation at a time; it is
not an invocation of _presented_degree_power. The symmetric/divided cases use
the actual [powers owner][native-powers]. Keep the free-cover/projection
equations above alongside the numerical assertions.

For M1, each degree-two tensor/symmetric/exterior/divided result has the original
M1 as its public power_source, degree2, coefficient ring ZZ, empty actual chosen
generating set and its actual zero element. No positive-degree source is
replaced. For degree0, symmetric_power(0), exterior_power(0) and
divided_power_module(0) are literally R=ZZ.regular_module(). In contrast
S=M_n.tensor_power(0) is the selected structured module constructed over R:
require S.power_source() is M_n, S.power_degree()==0 and S.base_ring() is ZZ.
Using the actual sole framing labels of R and S, construct the public checked
maps u:R→S and v:S→R taking those chosen generators to one another; require
v*u==R.End().one(), u*v==S.End().one(), and their actual endpoints by identity.
Do not assert S is R or replace S by R. These generator-map comparisons close
the degree0 endpoint precisely without involving a later graded inclusion.

### Exact admitted and undecided map checks for T017

In the additional named selector, use the same original M2 and D2=Γ²(M2).
Set x2=D2.quadratic(M2(1)), and construct
h=M2.Mor(D2)({label:2*x2},check=True) using M2's actual generator label.
Require h.domain() is M2, h.codomain() is D2,
h(M2.module_generator(label))==2*x2, h.linearity_decision() is True,
4*x2==D2.zero() and 2*x2!=D2.zero(). This is an admitted nonzero linear map.
Keep both existing decided-false negative selectors unchanged.

For the adic shear cokernel M below, let ga=M.module_generator("a") and
gb=M.module_generator("b"). Its original relation images are a and a+b in
the selected cover. The public comparisons ga==M.zero() and
ga+gb==M.zero() are actual propositions with ask(...) is Unknown: the adic
owner has no relation submodule and the non-diagonal presentation has no
diagonal decision. Construct k=M.Mor(M)({"a":ga,"b":gb},check=False).
The [generator-image validator][native-linear] visits exactly these
relation equations, so p=k.linearity_decision() is a proposition in
Propositions, ask(p) is Unknown, and bool(p) raises TypeError containing
`has no Python truth value`. Neither a returned False nor a returned True
passes this selector. Require the actual k domain/codomain are M and its
specified public generator images are ga,gb.

Reconstruct the same generator assignment with check=True and require
ValueError containing both `is not known to be` and
`its linearity decision is is_linear(`. It must not use the decided-false
`generator images do not define a linear map` diagnostic, coerce the
proposition, or admit the map as established. The source's lazy unchecked
construction and checked admission remain distinct; the mathematical identity
map does exist, while this particular relation computation has not established
it. This control uses an actual admitted parent and its existing equality
algorithm, not a mocked Unknown result.

[native-ring-foundation]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/rings/ring_foundation.py
[native-modules]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/pure/modules.py
[native-powers]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/powers.py
[native-linear]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/module_morphisms/module_morphisms.py
