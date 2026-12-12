# Implementation Plan: Native prerequisites for the CAS leaves

**Date**: 2026-12-12

**Spec**: [spec.md](spec.md)

**Status**: Planning complete only when the shared research-plan review passes; no native implementation is asserted

## Technical context

| Concern | Existing owner and constraint |
| --- | --- |
| Language and runtime | Python `>=3.14` as declared by [pyproject.toml](../../pyproject.toml), inside the repository's existing prepared Sage runtime; retain its configured toolchain and package ownership |
| Mathematical dependencies | The existing Sage category, finite-layout, initial-topology, module and quotient implementations; exact formal APIs are supplied independently by `lean-categories` and bound by `lean-cas-dsl-leaves` |
| Tests and feedback | Existing `tests/topology/`, `tests/groups/` and `tests/modules/` Sage cases, the central `just test-file FILE [CASE]` selector and unchanged private commit/push gates |
| Test limits | Retain the configured per-test ceilings and 60-second hang bound from `pyproject.toml` and constitution E1; no replacement threshold or omitted acceptance |
| Data and scope | Three existing native operation families; no new storage format, runtime, semantic registry or implementation adapter |

## Execution gate and work allocation

Every task waits for cas-dsl [T172][core]. The coordinator then selects the corresponding
parent T136, T142 or T143 and may assign reproduction and repair of its already declared
native operations independently of the remaining formal API work. The results join at
the receiving leaf's constructor, map and release tasks, as shown in the graph. It assigns
an implementer rooted in `sage-extensions` to this feature and separate implementers to
`lean-categories`, `lean-cas-dsl-leaves` and `cas-dsl` for their own changes. Parent and child
links are in [tasks.md](tasks.md). A single worker does not implement across those owners.
Use the repository's shared SpecKit research-plan/execute lifecycle and preserve existing
task ordering for unrelated native work. Do not activate these repairs ahead of the core.

## Source-grounded repair sites

| Group | Existing source and problem | Required route |
| --- | --- | --- |
| N1 / CAS T136 | `src/sage_extensions/categories/topological_spaces.py`: `_FiniteTopologyData.open_subsets` filters the whole power object; `TopologicalSpaces.subspace` uses `open_witness` with a largest candidate and a combinations loop | Return actual stored opens; pull them back along the selected set mono and deduplicate; use the existing initial-topology factor and actual continuity admission |
| N2 / CAS T142 | `src/sage_extensions/categories/functors/g_sets.py`: `FreeGSetFunctor._apply_object` and `CofreeGSetFunctor.__init__` call `finite_ordered_set(G)` | Reuse the explicit private finite point layout and its comparison to U(G); preserve actual public action/adjunction objects and map evaluation |
| N3 / CAS T143 | `src/sage_extensions/categories/modules/powers.py`: `_presented_degree_power` calls `module.is_zero()` for a chosen finite presentation | Find the existing zero owner, repair admitted quotient parents there, and consume it without changing ring, module, cover, quotient or map endpoints |

These are observations of the source examined for planning, not evidence that any fix
has been implemented. Search and inspect the current owner and direct callers before
changing them; extend the sanctioned path instead of copying it into a new adapter.

## Milestones

| Milestone | Local tasks | May begin when | Complete when |
| --- | --- | --- | --- |
| N1: exact native finite topology operations | T001–T004 | Core gate; existing declared native finite topology/subspace contract and selected set mono | Actual open family, relabeled and empty subspaces, inclusion, continuous nonidentity factor and rejection controls pass native checks |
| N2: finite action construction without public ordering | T005–T008 | Core gate; existing declared native free/cofree action and adjunction contract | Free/cofree maps, components, transpose round trips, triangles and naturality pass on S3 before and after a private layout permutation |
| N3: admitted module powers with exact endpoints | T009–T012 | Core gate; existing declared native finite-presentation and power contract on the selected zero/nonzero parents | Zero/nonzero quotient parents, fixed cover/quotient/unit and actual symmetric/divided degree maps pass the finite-free and integral native checks |

Within each group the regression precedes the implementation and the integrated native
check follows it. No artificial dependency between independent groups is introduced;
the CAS parent order chooses which is eligible. Reproduction of the existing native
integral zero-predicate failure does not wait for the full Modules@1 formal release.
Declaring or binding a new mathematical operation does wait for its exact formal API;
that prerequisite is enforced at the affected leaf task. The whole parent T143 remains
unfinished until both its finite-free and integral requirements hold.

## Verification and handoff

Use the repository's shared Sage runtime and prescribed `test-file`/pytest routes, with
the existing test limits and timing records. Do not run Sage category tests in an
ordinary Python environment. Native tests cover the actual entrypoint and maps;
`cas-dsl` independently runs its unchanged `.cas` suites. Existing expected values and
mathematical contracts are not edited to fit a native result.

Each final task in a group supplies the native commit, supported constructor/API and
test command/results to the corresponding leaf implementer through the owner task.
That implementer updates the existing leaf adapter and runs its leaf checks. A separate
cas-dsl implementer executes the full parent fixture and negatives, with all original
assertions. A new formal gap returns to an existing or newly decomposed owner-local
`lean-categories` task; no native theorem surrogate or unchecked consumer workaround is
accepted. Normal commit and task records carry this information; no parallel registry
or new reporting mechanism is required.

## Constitution check

This plan keeps mathematics in `lean-categories`, repairs the single native owner,
uses actual maps instead of dimensions alone, and preserves the leaf boundary.
CAS transport obtains constructor inputs only by composition of declared public APIs.
Private Sage machinery is not a semantic transport mechanism and is not proof of
functorial transport. The implementer must pass the shared review before completion.

The [constitution](../../.specify/memory/constitution.md) delegates substantive rules
to the existing governing sources. The source-grounded repair table fixes the `OWN-*`
owner for each change; the native regression and endpoint requirements preserve the
applicable `API-*`, `CON-*`, `ENG-*` and `STY-*` contracts. Existing `ENV-03` timing
records and constitution E1/E2 test tiers remain required. The finite native repairs
use their existing declared mathematical contracts; a missing mathematical notion
returns to its formal owner before dependent work proceeds. No rule exception is
requested by this plan.

[core]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate

The [checked dependency graph](dependencies.dot) records the exact owner-task prerequisites. The existing Spec Kit task files remain the allocation and completion authority.

## Existing focused validation route

Use the prepared Sage environment required by the repository. The existing
public selector is `just test-file FILE [CASE]`; it delegates to the central
Sage profile and does not require a new runner. The topology unit exercises
`just test-file tests/topology/test_topological_spaces.sage` and
`just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage`.
The action unit exercises `just test-file tests/groups/test_group_adjunctions.sage`
and `just test-file tests/groups/test_g_sets_torsor_archive.sage`. The powers
unit exercises `just test-file tests/modules/test_powers.sage`. Select the
specific affected case during editing; run the full named files at each
complete native unit. The initial regression tasks require the actual expected
failure before repair; later tasks require the complete corrected behavior.
