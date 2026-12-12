# Design basis: native prerequisites for the CAS leaves

## Assignment and priority

The core-first CAS planning assignment requires real receiving tasks at each
implementation owner. This feature owns only the native repairs already named
by cas-dsl feature001 T136, T142 and T143. All three are downstream of the
mandatory T172 core transport gate. The finite core skeleton does not wait for
topology, group actions or module powers.

This is a planning change. It changes no mathematical or native implementation
and claims no test passed on repaired code. The future separate Sage implementer
must reproduce the recorded behavior through the public native entrypoints and
complete the entire named repair before handing it to a leaf implementer.

## Primary source findings

Sources were inspected at sage-extensions revision
`4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5`, including AGENTS.md, CONTRIBUTING.md,
README.md, justfile, the constitution and the existing owners below. The CAS
source plan and each leaf specification identify these prerequisites; their
recorded defects are inputs to future reproduction, not new runtime evidence.

| Consumer | Existing native owner | Source-backed required work |
| --- | --- | --- |
| cas T136; leaf082 Top@0 | `src/sage_extensions/categories/topological_spaces.py`; `tests/topology/test_topological_spaces.sage`; `tests/topology/test_the_induced_topology_of_a_subspace.sage` | Return the stored opens through their actual subset maps; repair subspace construction along a selected mono with a source that has no prior topology; retain actual continuous factors |
| cas T142; leaf074 Fun(BG,Sets)@0 | `src/sage_extensions/categories/functors/g_sets.py`; `tests/groups/test_group_adjunctions.sage`; `tests/groups/test_g_sets_torsor_archive.sage` | Repair the two callers of `finite_ordered_set(G)` for a finite group with no public order, using a private point layout and its public carrier comparison; retain free/cofree maps and adjunction data |
| cas T143; leaf075 AlgAss(R)@0 | `src/sage_extensions/categories/modules/powers.py`; `tests/modules/test_powers.sage`; the module category reached by `_presented_degree_power` | Repair the admitted quotient-module zero predicate at its owner and retain selected cover, quotient/projection and induced degree-map endpoints |

The exact consuming interfaces and independent examples are in the leaf owner:
[082 topology][top], [074 group actions][actions] and [075 powers][powers].
These source specifications exist at the pinned leaf baseline
`5251a1b91baed752d894f499bcb465bb3faec6cc`; they are requirements, not evidence
that their complete formal or computational implementation exists.

The formal source baseline is lean-categories
`a1cee9e98fb3c5a0365d1179655783e808c33f6d`. Existing feature001 T046 requires
TopCat and its continuous maps but also contains an unrelated later scheme
clause. Existing feature009 T006 requires group-action mathematics; T004–T005
and T012 retain module and graded-algebra obligations. These existing tasks
are not completed by naming them. The actual formal source already contains
`LeanCategories/ForMathlib/ActionCore.lean`, using Mathlib's `Action` API,
and `LeanCategories/Modules/DividedPowers/Basic.lean`, with
`dividedPowerAlgebraFunctor`, its actual map action and identity/composition
proofs. Those declarations are useful source interfaces; neither file claims
the entire finite-action or selected-degree/presentation API required here.
The native source cannot supply the missing mathematical semantics.

At this design-review stage, the coordinated receiving allocations are
**proposed**: lean-categories feature001 T428–T430 for complete Top@0,
feature009 T141–T143 for finite action/adjunction APIs, feature009 T144–T146
for admitted power/quotient/map APIs, and leaves082/074/075 T001–T003.
CAS T172 is likewise the proposed core acceptance task; existing CAS T136,
T142 and T143 are present at source revision
`596dd9c79968ab2f09dc456cc23774d530891cf6`.
The corresponding owner design candidates are separately reviewable:

| Owner | Current design-stage locator | Status |
| --- | --- | --- |
| lean-categories | `/home/dzack/gitclones/.worktrees/lean-categories-core-first-20261212`, commit `9685d7156e8bf5ee4905d8027265dfe731a8544e`, `specs/010-public-api-functorial-transport/research.md` | Design-only candidate; proposed child tasks await their proper specification/plan stages |
| lean-cas-dsl-leaves | `/home/dzack/gitclones/.worktrees/leaves-core-first-20261212`, commit `ccf880754a2586a4c20d76d7049f800e4fab7bbd`, `specs/089-core-transport-witnesses/research.md` | Initial design candidate under repair; no task-bearing release |
| cas-dsl | `/home/dzack/gitclones/.worktrees/cas-dsl-core-first-20261212`, source baseline above and feature001 `contracts/functorial-transport.md` | The core contract is proposed implementation work, not evidence that T172 passed |

Each owner must pass its design, specification and task stages; no design-only
commit is a task-bearing release. Before final plan publication, verify and
record the actual owner-local task files, exact child IDs and their attributable
task-bearing revisions. Until then the graph is a proposed dependency design
and dispatches no implementer. The general proofs and original broader parent
obligations remain at lean-categories. A native example or CAS port cannot
replace them.

## Selected approach and alternatives

Repair each operation in its existing mathematical/native owner. The topology
repair consumes the actual ambient opens and the selected mono through the
existing initial-topology factor; the group-action repair keeps private layout
behind public carrier comparisons; the powers repair uses the owning module's
public zero decision instead of a powers-only fallback. Tests use independently
specified public results on the exact admitted domains and preserve selected
endpoints, inverse/factor equations and subsequent public use.

A CAS-specific replacement algorithm, forwarding leaf or extra semantic packet
would duplicate these owners and conceal the same defect from other native
callers. Those approaches do not meet the assignment. Native storage remains an
implementation choice; no layout, stored constructor history or private Sage
attribute may become a mathematical source guarantee in the CAS transport.

The coordinator allocates separate implementers in Sage, lean-categories,
lean-cas-dsl-leaves and cas-dsl. After T172, the Sage worker may reproduce and
repair an already declared native operation through its existing contract while
the formal owner completes the corresponding mathematical API. This follows
AGENTS.md, “Independent implementation work can continue while a formalization
request is open”: it does not authorize a new public mathematical notion.
Any actual missing semantics blocks the work that needs it until formal release.

The results join at the leaf boundary: native T004/T008/T012 and the formal
constructor/API child feed the respective leaf T001; the formal map child feeds
leaf T002; the formal release child feeds leaf T003. Each dependency must be a
compatible checked candidate or published interface as that owner task requires.
The leaf consumes the actual native commit and public interface, not a status
note. The leaf and CAS workers retain their full original acceptance, including
the original negatives. A native repair does not close a mathematical frontier.

## Planned complete units

The topology unit includes reproduction, stored opens, subspace/factor repair
and complete focused owner acceptance. The action unit includes reproduction,
both free and cofree repairs, actual maps and both adjunctions' full selected
controls. The powers unit includes reproduction, the owning zero predicate,
actual quotient/degree maps and all affected native continuation controls. Each
unit ends with a committed owner result, not a stub or a documentation milestone.

The later plan/task stages preserve these units as T001–T004, T005–T008 and
T009–T012. They add no independent scheduler or new archive of acceptance.

## Reproducible source locators

The existing native owners are pinned at the Sage baseline above:
[topology source][native-top], [action source][native-actions] and
[power source][native-powers]. Their corresponding Git blobs are
`343f3bf7c40eba9b8b4e9886cb09578bb1c14879`,
`a7ad455086820cdac4cadfe367897f5198785269` and
`c05b9b07ad0897c0c6d836e721e27d25b504031b`.
The formal source interfaces are [ActionCore][formal-actions] and
[DividedPowers.Basic][formal-powers], with blobs
`97ab966402a075d7651892d5eb1948963429de44` and
`06aef586a70af9a75cfd7b30155b847c3e01937b`.
These locators support the source findings; future allocated tasks are not
substituted for existing source evidence.

[top]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/5251a1b91baed752d894f499bcb465bb3faec6cc/specs/082-topological-spaces/spec.md
[actions]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/5251a1b91baed752d894f499bcb465bb3faec6cc/specs/074-group-actions-sets/spec.md
[powers]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/5251a1b91baed752d894f499bcb465bb3faec6cc/specs/075-associative-unital-algebras/spec.md
[native-top]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/topological_spaces.py
[native-actions]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/functors/g_sets.py
[native-powers]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/powers.py
[formal-actions]: https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/LeanCategories/ForMathlib/ActionCore.lean
[formal-powers]: https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/LeanCategories/Modules/DividedPowers/Basic.lean

The [checked dependency graph](dependencies.dot) records the proposed complete
receiving-leaf closure and independent native/formal branches. Full mathematical
and category prerequisites remain at their existing owners.
