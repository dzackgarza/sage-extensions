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

## Milestone N1 — Exact native finite topology operations (CAS T136)

**Acceptance**: Complete stored-open/subspace/factor behavior through the actual native public API, with the selected endpoints and all named controls; publish the complete repair to the separate leaf082 implementer.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 1: T001
Paths: tests/topology/test_topological_spaces.sage, tests/topology/test_the_induced_topology_of_a_subspace.sage, :(glob)records/timing/**

- [ ] T001 [US1] Add and commit failing native regressions for the actual stored open-family
  path and the relabeled three-point-chain subspace along a selected set mono whose
  source has no prior topology. Extend
  `tests/topology/test_the_induced_topology_of_a_subspace.sage` and
  `tests/topology/test_topological_spaces.sage`; replace their incorrect largest-candidate
  explanation with the formal inverse-image contract. Include the exact open family,
  selected inclusion, empty subspace, nonidentity compatible factor and a map failing
  continuity. **Check**: the focused Sage run reaches the real public entrypoints and
  fails on the identified old behaviours with independently specified expectations.
  **Depends**: cas-dsl T172; the existing native finite topology/subspace contract and selected set mono. The complete Top@0 formal release is a leaf-publication prerequisite, not a prerequisite to reproducing this native defect.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/topology/test_topological_spaces.sage` and `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage` in the prepared Sage environment; use the actual affected case while editing.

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
  of actual ambient opens along the selected mono. Reuse the generic initial-topology
  factor, retain the inclusion over that mono, and require the continuity and factor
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

- [ ] T005 [US2] Add and commit public native S3 free/cofree regressions in
  `tests/groups/test_group_adjunctions.sage` for a finite group with no selected public
  ordering. Fix the expected noncommuting action evaluations, a nonidentity set map,
  selected unit/counit components and Hom transposes from the formal action contract.
  Include a permuted private point layout and its carrier comparison. **Check**: the
  focused Sage run reproduces both `finite_ordered_set(G)` admission failures in the
  existing free/cofree callers, without weakening `FiniteOrderedSets`. **Depends**:
  cas-dsl T172; the existing native free/cofree action and adjunction contract. The complete formal action API is joined at the receiving leaf tasks.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/groups/test_group_adjunctions.sage` and `just test-file tests/groups/test_g_sets_torsor_archive.sage` in the prepared Sage environment; use the actual affected case while editing.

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

- [ ] T009 [US3] Add and commit native regressions in `tests/modules/test_powers.sage` that
  reach `_presented_degree_power` through admitted zero and nonzero quotient-ring module
  parents with chosen finite presentations. Record the selected ring, module, cover,
  quotient/projection and degree-map endpoints in the assertions. Reproduce the missing
  zero predicate on the actual admitted parent, without changing carriers. **Check**:
  the focused Sage run fails at the identified owner path with expected mathematics
  fixed by the existing declared operation and leaf contract. **Depends**: cas-dsl T172;
  the existing native chosen-finite-presentation/power contract on the admitted selected
  quotient parents. Reproducing this owner zero-predicate failure does not wait for the
  whole Modules@1 formal release; binding its mathematical API does.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage` in the prepared Sage environment; use the actual affected case while editing.

### Unit 6: T010, T011, T012
Paths: src/sage_extensions/categories/modules/powers.py, :(glob)src/sage_extensions/categories/modules/**, src/sage_extensions/categories/modules.py, tests/modules/test_powers.sage, :(glob)records/timing/**

- [ ] T010 [US3] Locate and repair the public zero predicate at the owning module category
  used by T009; consume that operation in
  `src/sage_extensions/categories/modules/powers.py:_presented_degree_power`.
  Inspect the immediate parent/category owners before editing and reuse their existing
  decision mechanism. Do not add a powers-only substitute, catch a missing method as
  nonzero, or convert the module to a different carrier. **Check**: T009's zero/nonzero
  controls pass with the original ring and presentation. **Depends**: T009.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.
  **Focused route**: `just test-file tests/modules/test_powers.sage` in the prepared Sage environment; use the actual affected case while editing.

- [ ] T011 [US3] Complete the native symmetric/divided quotient and induced-degree-map
  paths exercised by `tests/modules/test_powers.sage`, repairing any failing endpoints
  in their existing owners reached from `categories/modules/powers.py`. Preserve the
  actual cover, projection, degree-one unit and quotient maps; use the existing native
  extension and relation quotient. **Check**: the fixed finite-free and cyclic integral
  examples of [feature 075][powers] pass on actual selected degree modules, including
  reduction/inclusion/composition, nonzero homogeneous squares and degree-one products;
  nonlinearity and nonannihilating extensions remain rejected. **Depends**: T010.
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
[top]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/082-topological-spaces/spec.md
[actions]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/074-group-actions-sets/spec.md
[powers]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/075-associative-unital-algebras/spec.md

[formal001]: https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md
[formal005]: https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md
[formal009]: https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md

The [checked dependency graph](dependencies.dot) records the exact owner-task prerequisites. The existing Spec Kit task files remain the allocation and completion authority.
