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

  and preserve the named existing continuity case in the two actual topology
  test files. Use the fixed two-point stored family, relabelled three-point
  chain, empty plain-set mono and nonidentity compatible factor with literal
  opens and endpoints. Replace the old largest-candidate explanation with the
  inverse-image contract. **Check**: each named selector reaches its real public
  operation. Record the stored-open dependency tripwire and the relabelled
  chain's actual missing-empty-open ValueError separately; no arbitrary suite
  failure or fabricated ordinary-run exception satisfies the red check.
  **Depends**: cas-dsl T172; the existing native finite topology/subspace contract and selected set mono. The complete Top@0 formal release is a leaf-publication prerequisite, not a prerequisite to reproducing this native defect.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: run each literal `just test-file FILE CASE` command in
  [N1 controls](plan.md#n1-controls), preserving its exact expected failure.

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

  `src/sage_extensions/categories/topological_spaces.py` with distinct inverse images
  of actual ambient opens along the selected mono. Retain the actual `(space,
  inclusion)` result and construct the compatible factor through the existing
  public continuous Mor; require the continuity and factor
  equations for supplied arrows. **Check**: all T001 subspace/empty/factor controls pass,
  including the relabeled nonidentity factor and rejection of the noncontinuous map;
  no preexisting topology on the mono source is required. **Depends**: T002.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/topology/test_topological_spaces.sage` and `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage` in the prepared Sage environment; use the actual affected case while editing.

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

  `tests/groups/test_group_adjunctions.sage`: the actual S3 free construction,
  cofree construction and their two explicit private-layout comparisons. Use
  the fixed adjacent transpositions, swap and literal k values; check each
  stated point equation, actual unit/counit triangle, Hom transpose and
  naturality equation. **Check**: the two construction selectors reproduce
  the exact `finite_ordered_set(H)` missing-selected-enumeration TypeError in
  their respective current callers. The comparison case preserves the same
  actual group and all public maps, without weakening `FiniteOrderedSets`.
  **Depends**:
  cas-dsl T172; the existing native free/cofree action and adjunction contract. The complete formal action API is joined at the receiving leaf tasks.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: each of the three literal `just test-file FILE CASE`
  commands in [N2 controls](plan.md#n2-controls), with the specified red predicate.

### Unit 4: T006, T007, T008

Paths: src/sage_extensions/categories/functors/g_sets.py, tests/groups/test_group_adjunctions.sage, tests/groups/test_g_sets_torsor_archive.sage, :(glob)records/timing/**

- [ ] T006 [US2] Repair `FreeGSetFunctor._apply_object` and its induced-map
  path in `src/sage_extensions/categories/functors/g_sets.py` using the
  existing private finite point layout and comparison to U(G). Keep the
  selected free action, actual product carrier and map action.
  **Check**: the free construction and free-only layout comparison pass on
  all 12 points, including the action, unit/counit, both transpose round trips,
  triangles and nonidentity swap-map naturality. Neither selector constructs
  the cofree adjunction. **Depends**: T005.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage test_s3_free_action_without_public_order`
  and `just test-file tests/groups/test_group_adjunctions.sage test_free_private_layout_comparison_preserves_public_maps`.
  The joint comparison and full files are T008's complete-unit gate.

  `src/sage_extensions/categories/functors/g_sets.py` using the existing private finite
  point layout and comparison to U(G). Keep the selected free action, actual product
  carrier and its map action. **Check**: the free S3 controls of T005 pass for both
  layouts, including action evaluation, unit, counit and nonidentity induced map.
  **Depends**: T005. **Supplies**: T142's native free-action prerequisite.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage` and `just test-file tests/groups/test_g_sets_torsor_archive.sage` in the prepared Sage environment; use the actual affected case while editing.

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

  `src/sage_extensions/categories/functors/g_sets.py` with the same private layout
  discipline. Reuse the native function object and postcomposition; preserve the left
  action convention and actual selected endpoints. **Check**: T005's cofree S3 action,
  evaluation at identity, unit/counit and nonidentity map controls pass before and after
  layout permutation. **Depends**: T006. No second action or adjunction implementation.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage` and `just test-file tests/groups/test_g_sets_torsor_archive.sage` in the prepared Sage environment; use the actual affected case while editing.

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
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: every literal `just test-file FILE CASE` in the two
  N3 tables. Use the existing governed failing-regression checkpoint before
  the repairs; this task does not mark any later implementation complete.

  `tests/modules/test_powers.sage`, preserving its original finite-free and
  cyclic cases. Use the actual quotient-ring parents with ideals1,2,4 and the
  fixed selected cover/unit, symmetric/divided reduction/inclusion/product
  controls. Add both explicit checked linear-admission negatives; they are not
  already present in the original powers test file. **Check**: the first
  selector records the actual missing `is_zero` call at
  `_presented_degree_power` on the admitted chosen-presentation quotient;
  retain the precise exception/stack. Each other selector records its own
  real endpoint/result/admission observation against the fixed equations;
  arbitrary whole-file failure is insufficient. **Depends**: cas-dsl T172;
  the existing native chosen-finite-presentation/power contract on the admitted selected
  quotient parents. Reproducing this owner zero-predicate failure does not wait for the
  whole Modules@1 formal release; binding its mathematical API does.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: all six literal `just test-file FILE CASE` commands in
  [N3 controls](plan.md#n3-controls), with their fixed positive/negative oracles.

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
  or add a powers-local substitute.
  **Check**: the four independent predicate selectors give M1/M2/M4=True/False/False;
  the actual adic shear's generator equalities and direct public fallback remain
  Unknown and reject Boolean coercion; ordinary represented PID/field and
  restricted-scalars answers remain correct. The nonzero QQ-as-ZZ restriction
  must not require a finite ZZ generating family. **Depends**: T009.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: the four exact T010 CASE commands in
  [independent selectors](plan.md#independent-zero-predicate-and-continuation-selectors);
  no later degree-map construction is needed to decide this public interface.

  `ModulesWithChosenFinitePresentation.ParentMethods` in
  `src/sage_extensions/categories/modules/pure/modules.py`, the actual category
  admitted by `_presented_degree_power` and quotient-ring self-module placement.
  Decide whether every selected finite module generator equals the public zero
  using the existing equality/conjunction semantics, retaining an undecided
  proposition when necessary. Preserve the specialized represented-backend
  and restricted-scalars predicates; neither currently covers this whole public
  category. Consume the resulting public operation in `powers.py` without a
  powers-only substitute, forced stronger placement, missing-method-as-nonzero
  catch or replacement carrier. **Check**: T009's named M1/M2/M4 predicate/power
  case passes on the original ring, module and selected presentation.
  **Depends**: T009.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage` in the prepared Sage environment; use the actual affected case while editing.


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
  `_divided_relations` and `_divided_square`, consuming T010's actual
  public predicate and the existing selected-presentation constructor.
  Preserve the original module and degree, exact base ring, quotient and
  relation generators. The source already implements these constructions;
  qualification must not replace them with a second cyclic formula.
  **Check**: the independent quotient selector has the exact M1 zero/degree0,
  M2 symmetric/tensor order2, M2 divided orders4/2/8 and M4 divided-square
  order8, with their real generators and relations. No ambient inclusion or
  induced degree map is required yet. **Depends**: T010.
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
  The source already supplies the nonzero-relation rejection; invoke it with
  `check=True` and do not move rejection to an interpreter or algebra transpose.
  **Check**: establish 2x2≠0 and 2*B.one()≠0 independently, then require the two
  stated ValueErrors for the actual M2 generator assignments into Gamma2(M2)
  and U(Sym(ZZ**1)). Preserve correct admitted linear maps and undecided
  proposition behavior. **Depends**: T013, T015.
  **Commit gate**: `just test-commit` (private), plus this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage test_nonlinear_divided_square_generator_is_rejected_at_linear_admission`
  and `just test-file tests/modules/test_powers.sage test_nonannihilating_symmetric_extension_is_rejected_at_linear_admission`.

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

  in [N3 controls](plan.md#n3-controls). Repair the actual symmetric quotient
  owner `algebras/framed_free_algebras.py:_symmetric_algebra_of` and its chosen
  presentation/projection in `algebras/{free_algebras,algebras}.py` where needed;
  repair the common algebra map/unit in `functors/free_algebras.py` and actual
  homogeneous relation quotient/inclusion/degree-map owners in `modules/powers.py`.
  Preserve the source module, selected cover, quotient, unit and every map
  endpoint fixed by the controls. Keep the two negative cases at the existing
  `ModuleMor(...,check=True)` / selected-domain-relation validator in
  `modules/module_morphisms/module_morphisms.py`; require the exact nonzero
  relation images and stated ValueErrors before any algebra transpose.
  **Check**: all six N3 cases and original finite-free/cyclic cases pass,
  including the literal symmetric and divided reduction/inclusion/composition
  equations. No separate torsion-polynomial evaluator or hidden carrier
  conversion supplies a result. **Depends**: T010.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage` in the prepared Sage environment; use the actual affected case while editing.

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
