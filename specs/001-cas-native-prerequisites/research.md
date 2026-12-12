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
[082 topology][top], [074 group actions][actions] and [075 powers][powers]. The
formal receiving tasks are lean-categories feature001 T386 for complete Top@0,
feature009 T057 for complete finite action/adjunction APIs, and feature009 T058
for complete admitted power/quotient/map APIs. Their general proofs and original
broader parent obligations remain at lean-categories. A native example or a CAS
port cannot replace those proofs.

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
lean-cas-dsl-leaves and cas-dsl. The Sage worker consumes the complete published
formal/API prerequisite, repairs and validates the native owner, then gives its
actual revision and public interface to the leaf worker. The leaf and CAS
workers retain their full original acceptance, including the original negative
fixtures. A native repair does not mark the parent mathematical frontier done.

## Planned complete units

The topology unit includes reproduction, stored opens, subspace/factor repair
and complete focused owner acceptance. The action unit includes reproduction,
both free and cofree repairs, actual maps and both adjunctions' full selected
controls. The powers unit includes reproduction, the owning zero predicate,
actual quotient/degree maps and all affected native continuation controls. Each
unit ends with a committed owner result, not a stub or a documentation milestone.

The later plan/task stages preserve these units as T001–T004, T005–T008 and
T009–T012. They add no independent scheduler or new archive of acceptance.

[top]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/082-topological-spaces/spec.md
[actions]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/074-group-actions-sets/spec.md
[powers]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/075-associative-unital-algebras/spec.md

The [checked dependency graph](dependencies.dot) records this owner slice, including the complete receiving leaf/notebook closure. Full formal and category prerequisites remain at their existing owners.
