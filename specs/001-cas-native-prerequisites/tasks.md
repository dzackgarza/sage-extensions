# Tasks: Native prerequisites for the CAS leaves

**Input**: [spec.md](spec.md), [plan.md](plan.md), the existing native owners and their tests.

**Owner**: a separately assigned `sage-extensions` implementer.

**Status**: every implementation task is unchecked and blocked by cas-dsl [T172][core].

## Cross-repository dependencies

| Parent in cas-dsl feature 001 | Children here | Other repository work required |
| --- | --- | --- |
| [T136][parent] | T001–T004 | `lean-categories` [001:T428–T430][formal001] supplies the complete Top@0 API independently of the later scheme clause; separate `lean-cas-dsl-leaves` implementer binds [feature 082][top]; separate cas-dsl implementer runs full T136 |
| [T142][parent] | T005–T008 | `lean-categories` [009:T141–T143][formal009] supplies the complete finite action/adjunction API; separate `lean-cas-dsl-leaves` implementer binds [feature 074][actions]; separate cas-dsl implementer runs full T142 |
| [T143][parent] | T009–T012 | `lean-categories` [009:T144–T146][formal009] supplies the complete admitted power/quotient/map API; separate `lean-cas-dsl-leaves` implementer binds [feature 075][powers]; separate cas-dsl implementer runs full T143 |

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

- [ ] T001 [US1] Add the three exact new [N1 native cases](plan.md#n1-controls)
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

- [ ] T003 [US1] Replace `TopologicalSpaces.subspace`'s `open_witness`/combinations path in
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

- [ ] T005 [US2] Add the three exact [N2 native cases](plan.md#n2-controls) in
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

- [ ] T006 [US2] Repair `FreeGSetFunctor._apply_object` and its induced-map path in
  `src/sage_extensions/categories/functors/g_sets.py` using the existing private finite
  point layout and comparison to U(G). Keep the selected free action, actual product
  carrier and its map action. **Check**: the free S3 controls of T005 pass for both
  layouts, including action evaluation, unit, counit and nonidentity induced map.
  **Depends**: T005. **Supplies**: T142's native free-action prerequisite.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage` and `just test-file tests/groups/test_g_sets_torsor_archive.sage` in the prepared Sage environment; use the actual affected case while editing.

- [ ] T007 [US2] Repair `CofreeGSetFunctor.__init__` and its induced-map path in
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

- [ ] T009 [US3] Add all six exact [N3 native cases](plan.md#n3-controls) to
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

### Unit 6: T010, T011, T012
Paths: src/sage_extensions/categories/modules/pure/modules.py, src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py, src/sage_extensions/categories/modules/powers.py, src/sage_extensions/categories/modules/module_morphisms/module_morphisms.py, src/sage_extensions/categories/functors/free_algebras.py, src/sage_extensions/categories/algebras/framed_free_algebras.py, src/sage_extensions/categories/algebras/free_algebras.py, src/sage_extensions/categories/algebras/algebras.py, tests/modules/test_powers.sage, :(glob)records/timing/**

- [ ] T010 [US3] Supply the guaranteed zero predicate on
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

- [ ] T011 [US3] Complete the five named cover/map/product/admission continuations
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
| FR-006 | T009, T011, T012 |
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
