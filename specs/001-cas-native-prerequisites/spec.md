# Feature Specification: Native prerequisites for the CAS leaves

**Created**: 2026-12-12

**Status**: Specified; implementation blocked by the CAS core transport gate

**Implementation owner**: `sage-extensions`, with a separately assigned implementer in this repository

**Parent work**: cas-dsl feature 001 tasks T136, T142 and T143

## Purpose and priority

Repair three identified native prerequisites when their consuming CAS leaf is ready.
This feature implements no CAS category runtime and establishes no mathematical definition.
All implementation tasks require the passing [cas-dsl T172 core transport gate][core].
The minimal leaves used to prove that gate do not depend on these repairs.
After that gate, an already declared native operation can be reproduced and repaired
through its existing contract while the corresponding formal API work proceeds.
The formal and native results join at their consuming leaf tasks. A genuinely missing
mathematical notion blocks work that needs it until its formal owner releases it.
Native repair is part of completing the selected consumer,
not a reason to promote topology, group actions or powers ahead of the core mechanism.

For a CAS functor from C to D, every target constructor input must be composed from
outputs of public APIs guaranteed for every object of C. The map action must likewise
use the declared source morphism APIs. Native private representation is not a category
interface: no inherited methods, transported data packets, remembered constructor
inputs, provenance or backend-specific field reads can supply the functor's semantics.
The native implementation supplies the computational operation behind a leaf; the
formal owner supplies its mathematical contract, and cas-dsl supplies transport.

## Sources and ownership

The [repository architecture](../../CONTRIBUTING.md#preamble-architecture-specification)
and [constitution](../../.specify/memory/constitution.md) govern native changes.
The mathematical owner is [lean-categories][formal]. The implementation adapters belong
to [lean-cas-dsl-leaves][leaves]. This repository's implementer changes only native code,
native tests and their documentation. The coordinator dispatches a separate implementer
in each other owner; a missing formal prerequisite must have its own owner-local tasks
before the dependent native task executes. The links below specify the required APIs;
their presence does not claim that their formalization or implementation is complete.

| Native work | Parent CAS task | Declared leaf API | Formal owner tasks | Local children |
| --- | --- | --- | --- | --- |
| Finite open family and initial subspace topology | T136 | [Top@0][top] | [001:T428–T430][formal001] | T001–T004 |
| Free/cofree finite action layout | T142 | [Fun(BG,Sets)@0][actions] | [009:T141–T143][formal009] | T005–T008 |
| Zero predicate and selected power quotients/maps | T143 | [AlgAss(R)@0][powers] | [009:T144–T146][formal009] | T009–T012 |

The formal references name the coordinated receiving-task decomposition in
lean-categories, with three distinct implementation children for each complete named version:
constructor/API, map-action and typing laws, then remaining laws/comparisons/publication.
They reuse the earlier broad owners without waiting for unrelated scheme,
presented-group, operadic, Clifford or cohomology clauses. The leaf constructor binding
consumes the constructor/API child and the complete native repair; its map binding
consumes the map child; its publication consumes the release child. Existing native
regressions and repairs do not wait for the whole formal triple. They must use the
already declared native contract and must stop at any actual missing semantics.
The broad parents retain their full original closure; a feature document or catalogue
label is not proof.

At specification review, these new formal and leaf child IDs are proposed owner-local
task artifacts until their owners finish the proper task stage. Final publication of
this plan requires the actual receiving task files and their task-bearing revisions;
neither a design-only commit nor a draft in another workspace satisfies that check.
The accepted [design evidence](research.md#reproducible-source-locators) distinguishes
existing public contracts from the planned receiving tasks.

## User scenarios and independent acceptance

### User Story 1 — Use the selected finite topology (P1 after the core gate)

A leaf author asks the native public API for the stored opens and a subspace
along a selected mono, then uses the actual continuous inclusion and factor.
**Independent acceptance**: the relabeled three-point chain, empty subspace and
nonidentity factor have the exact expected opens/endpoints; a noncontinuous map
is rejected. This covers FR-001, FR-002 and the topology part of FR-007/FR-008.

### User Story 2 — Apply finite group actions without a public order (P1 after the core gate)

A leaf author constructs both free and cofree actions and uses their actual
maps, unit/counit and Hom transposes, without selecting a public ordering of G.
**Independent acceptance**: the noncommuting S3 and permuted-private-layout
controls preserve actual action/map evaluations and both adjunctions' equations.
This covers FR-003, FR-004 and their FR-007/FR-008 completion.

### User Story 3 — Continue through selected power quotients (P1 after the core gate)

A leaf author computes the admitted zero/nonzero module powers and continues
through their actual quotients and degree maps without replacing the carrier.
**Independent acceptance**: the finite-free and integral selected examples and
both specified negative extensions pass at their original coefficient ring,
presentation and endpoints. This covers FR-005–FR-008 for the powers repair.

## Required behaviour

- **FR-001 — Actual finite opens.** `_FiniteTopologyData.open_subsets` returns the
  stored open family through its native subset/carrier maps. It does not enumerate or
  demand an ordering of the entire power object. The selected empty and full opens,
  labels and inclusion maps are preserved. Source: [Top@0][top], Mathematical API @0.
- **FR-002 — Subspace along a selected set mono.** For the selected mono j:J→U(T),
  construct exactly the distinct inverse images of the actual ambient opens. J need
  not already be topological. Retain the continuous inclusion over j and the generic
  initial-topology factor for a continuous map with a compatible underlying factor.
  Arbitrary maps require continuity and the factor equation; neither `check=False`
  nor a largest-candidate-open test establishes them. Source: [Top@0][top].
- **FR-003 — Private action layout.** Free and cofree actions on a finite group work
  without public `FiniteOrderedSets` admission. Reuse the existing explicit finite point
  layout and its actual comparison to the same group carrier. Reordering that private
  layout changes coordinates only. Source: [Fun(BG,Sets)@0][actions].
- **FR-004 — Actual adjunction maps.** Preserve the selected F and C values, their
  action and map evaluation, both adjunctions' units, counits, common Hom transposes,
  triangle identities and naturality. The noncommuting S3 controls in the leaf contract
  distinguish multiplication sides and compare actual evaluations after a changed
  private layout; cardinalities alone do not establish this requirement.
- **FR-005 — Zero at its module owner.** `_presented_degree_power` accepts every
  quotient-ring module parent admitted by the selected presentation contract. Obtain
  the zero decision from its correct existing public owner, repairing that owner where
  necessary. Do not treat a missing method or an inconclusive result as a decision,
  replace the module, or change its selected coefficient ring or presentation.
- **FR-006 — Quotients and degree maps.** Reuse the native symmetric and divided
  relation quotients and actual induced maps with their selected endpoints, covers,
  projections and units. Repair a demonstrated endpoint mismatch at its native owner.
  The finite-free and cyclic integral continuations of [AlgAss(R)@0][powers] remain
  due, including the nonlinearity and nonannihilating-extension controls. No second
  torsion-polynomial evaluator or kernel-side replacement formula is permitted.
- **FR-007 — Independent regressions.** Native regressions exercise the sanctioned
  real public entrypoints, selected maps and nonidentity factors. Expected behaviour
  comes from the cited formal/leaf contracts and unchanged CAS acceptance, not a
  second call to the implementation under test. Commit the focused failing controls
  before their fixes and retain them after the repair.
- **FR-008 — Owner completion.** Each group supplies a native commit and passing
  native checks to a separate leaf implementer. The corresponding parent CAS task
  remains open until its complete formal, leaf and unchanged CAS acceptance passes.
  Checking these planning documents or finishing a native child does not close that task.

## Acceptance and boundaries

The native suite must distinguish the wrong three-point-chain restriction, a continuity
failure, public ranking admission of an unenumerated finite group, incorrect S3 action
evaluation, a missing quotient-module zero method and wrong degree-map endpoints.
The exact consuming `.cas` fixtures and all negatives remain in the [parent task list][parent].
This feature neither weakens them nor supplies replacement acceptance or a new catalogue.

T136 still includes finite limits/colimits and both topology adjunctions; T142 still
includes restrictions, stabilizers, full transporter fibres and finite action diagrams;
T143 still includes tensor, symmetric, exterior and divided powers and the integral
continuation. Native child completion is an input to that work, never its substitute.

## Completion criteria

All twelve tasks in [tasks.md](tasks.md) pass their stated checks on committed native
revisions. The leaf implementers consume those revisions and the unchanged parent
acceptance validates the public route. Documentation alone is not implementation evidence.

[core]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate
[parent]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md
[formal]: https://github.com/dzackgarza/lean-categories
[leaves]: https://github.com/dzackgarza/lean-cas-dsl-leaves
[top]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/082-topological-spaces/spec.md
[actions]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/074-group-actions-sets/spec.md
[powers]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/075-associative-unital-algebras/spec.md

[formal001]: https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md
[formal005]: https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md
[formal009]: https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md
