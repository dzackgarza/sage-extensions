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

These source observations use native commit
`4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5`. The relevant public owners are
[finite topology][native-topology], [free/cofree actions][native-actions],
[the module category][native-modules], [power quotients/maps][native-powers],
[free-algebra maps and unit][native-free-algebras], and
[linear admission][native-linear]. Inspect their current versions before future
implementation; no native result was inferred from a copied CAS interpreter.

| Group | Existing source and problem | Required route |
| --- | --- | --- |
| N1 / CAS T136 | `src/sage_extensions/categories/topological_spaces.py`: `_FiniteTopologyData.open_subsets` filters the whole power object; `TopologicalSpaces.subspace` uses `open_witness` with a largest candidate and a combinations loop | Return actual stored opens; pull them back along the selected set mono and deduplicate; construct the compatible factor through the existing public continuous Mor and check its inclusion equation |
| N2 / CAS T142 | `src/sage_extensions/categories/functors/g_sets.py`: `FreeGSetFunctor._apply_object` and `CofreeGSetFunctor.__init__` call `finite_ordered_set(G)` | Reuse the explicit private finite point layout and its comparison to U(G); preserve actual public action/adjunction objects and map evaluation |
| N3 / CAS T143 | `modules/powers.py:_presented_degree_power` admits `ModulesWithChosenFinitePresentation(R)`, whose `ParentMethods` in `modules/pure/modules.py` lacks `is_zero`; quotient-ring self-module placement enters precisely that public category | Supply the finite-generating-family zero decision on that public category using `module_generating_set`, `module_generator`, `zero` and existing three-valued conjunction/equality; retain the stronger represented and restricted-scalars specializations |

The two existing zero predicates do not close this gap: the one in
`modules/framed/finitely_generated/finitely_presented_modules.py` belongs to
the stronger `_SelectedFinitePresentationModules` refinement; the one in
`modules/pure/modules.py:RestrictedScalarsModules.ParentMethods` belongs to a
different construction. `rings/ring_foundation.py:_realize_self_module_placement`
places the admitted quotient ring in the public chosen-presentation category.
The repair belongs to that category's `ParentMethods`, not to a powers-local
fallback, forced backend placement or replacement quotient. A module with a
selected finite generating family is zero exactly when every generator is zero:
the forward implication is immediate, and the reverse follows by expressing
each element as a finite linear combination. Preserve undecided comparisons
through the existing proposition/conjunction semantics.

The symmetric quotient owner is
`algebras/framed_free_algebras.py:_symmetric_algebra_of`, with the actual chosen
presentation and quotient machinery in `algebras/free_algebras.py` and
`algebras/algebras.py`. The actual free-algebra map and unit owner is
`functors/free_algebras.py:_ModuleAlgebraFunctor` / `_ModuleAlgebraAdjunction`;
`functors/core.py:Adjunction` derives both Hom transposes from the fixed unit and
counit. The degree relation quotient, homogeneous inclusion and degree-map
owners remain in `modules/powers.py`. Linear admission is the existing
`modules/module_morphisms/module_morphisms.py:ModuleMor` and
`ModuleMorphismMethods._check_selected_domain_relations`. T011 repairs these
owners when the named controls expose an endpoint defect; it introduces no
second polynomial, quotient or degree-map evaluator.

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

### Fixed owner-task sources

The real task-bearing formal revision is
`eb5fa42b134265adb02d4068c8aff4699bb658dd`; the real leaf task-bearing revision is
`9a06953d6333339b2db5cf2293b88c0c07c82f40`. Their actual receiving tasks are:

| Native group | Formal constructor, map/law and release children | Receiving native leaf children |
| --- | --- | --- |
| N1 | [formal001 T428–T430][formal-top] | [leaf082 T001–T003][leaf-top] |
| N2 | [formal009 T141–T143][formal-actions] | [leaf074 T001–T003][leaf-actions] |
| N3 | [formal009 T144–T146][formal-powers] | [leaf075 T001–T003][leaf-powers] |

These commits establish actual task existence, not completed mathematics or
native implementation. Each later implementer consumes the subsequently
completed compatible API/release required by those tasks. The source snapshots
and their native task IDs are fixed for this planning handoff.

### Exact native controls and focused selectors

T001, T005 and T009 add the named controls below to the existing files before
repair. Each test runs the actual public native constructor/map. The literal
public expectations are fixed here; a different exception or arbitrary whole
file failure is not the required red observation. Existing cases remain intact.
After each repair, the same selectors must pass, followed by the full affected
files. The selector form is the existing `just test-file FILE CASE`.

#### N1 controls

Use owned finite points and the actual `TopologicalSpaces()` constructor.
For a subset, compare the actual included points and its inclusion map, not
only its cardinality.

| Case and actual file | Fixed public input and expected result | Initial failure predicate and command |
| --- | --- | --- |
| `test_stored_open_family_avoids_power_enumeration` in `tests/topology/test_topological_spaces.sage` | Construct `S = TopologicalSpaces()((0,1), ((), (1,), (0,1)))`, first verify both public points, then require `S.open_subsets()` to contain exactly the three stated subsets with their real inclusions | Install a test-owned sentinel only at the public whole-power ranking/enumeration boundary after successful construction. The old `condition_set` path asks for that unrelated traversal and triggers the sentinel; the repaired stored-open path must return all three real subsets without it. This tests the explicit no-global-power-traversal requirement; it does not assert that an ordinary two-point run already throws an exception. Run `just test-file tests/topology/test_topological_spaces.sage test_stored_open_family_avoids_power_enumeration`. |
| `test_relabelled_chain_subspace_has_exact_inverse_image_opens` in `tests/topology/test_the_induced_topology_of_a_subspace.sage` | Ambient `Y={0,1,2}` has opens `(), (0,), (0,1), (0,1,2)`; mono source is the plain set `Sets()((0,1))`, with `j(0)=Y(1)`, `j(1)=Y(0)`. `TopologicalSpaces().subspace(j)` returns `(B,i)` with exact opens `(), (1,), (0,1)`, `i.domain() is B`, `i.codomain() is Y` and the same point values | The old largest-witness rule omits the empty open and calls the real topology constructor with an invalid family, producing `ValueError` containing `must contain the empty set and the whole space`. The control must reach this call; a missing fixture/import failure is not sufficient. Run `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage test_relabelled_chain_subspace_has_exact_inverse_image_opens`. |
| `test_empty_subspace_and_nonidentity_compatible_factor` in the same subspace file | Empty plain-set mono into Y gives an empty space with its one empty/full open and exact inclusion. For B above, let D be the discrete two-point space and c send both points to the source label 1. Its compatible continuous factor `l:D→B` sends both points to B(1), is not the identity, and satisfies `i*l=j*c` on each real point. Construct/check l through the existing public `TopologicalSpaces().Mor`; no invented subspace-result `.factor` API | The relabelled B setup reaches the same precise old subspace failure; after repair assert the empty case and actual factor equation independently. Run `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage test_empty_subspace_and_nonidentity_compatible_factor`. |
| Existing `test_the_identity_on_points_is_continuous_from_sierpinski_to_indiscrete_but_not_back` in the topology file | For the fixed two-point Sierpinski and indiscrete spaces, the pointwise identity S→I is in the actual continuous Mor; I→S is not, because the inverse image of `{1}` is not open in I | Preserve this exact public rejection control. Run `just test-file tests/topology/test_topological_spaces.sage test_the_identity_on_points_is_continuous_from_sierpinski_to_indiscrete_but_not_back`. |

The tripwire substitutes no mathematical carrier, topology, action or result.
The actual constructor and returned open objects still run. The old largest-
candidate explanation in the existing subspace test docstring is replaced by
the inverse-image condition, including duplicate preimages and the empty open.

#### N2 controls

Use `H=Groups.S(3)`, `a=H([2,1,3])`, `b=H([1,3,2])`, `e=H.one()` and
`S=Sets()((ZZ(0),ZZ(1)))`. Here a and b are the adjacent transpositions on the
native points 1,2,3. The private six-element layouts are
`(e,a,b,a*b,b*a,a*b*a)` and `(b*a,e,a*b*a,b,a*b,a)`. They are storage layouts
with a comparison to the same actual group, never a public ordering of H.
Use the existing explicit-point-layout pattern `finite_ordered_set(tuple(group))`
from the native regular-action/torsor owner, not `finite_ordered_set(H)`.

| Case in `tests/groups/test_group_adjunctions.sage` | Fixed public equations | Initial failure predicate and command |
| --- | --- | --- |
| `test_s3_free_action_without_public_order` | `J=Sets().free_underlying_adjunction(H)`, F=J.left_adjoint(), U=J.right_adjoint(), j=J.unit(S), and X the actual left regular H-set. Let k(0)=a,k(1)=b and `u=J.mor_set_isomorphism_inverse(k,X)`. Require 12 free points, `u(b·j(0))=b*a`, `u(b·j(1))=e`, `J.mor_set_isomorphism_forward(u,S)=k`, both actual unit/counit triangles, and for the swap s on S, `F(s)(b·j(0))=b·j(1)` and `U(F(s))*j=j*s` | F(S) reaches the current `finite_ordered_set(H)` and raises `TypeError` containing `has no selected enumeration; supply its ordered points explicitly`. Run `just test-file tests/groups/test_group_adjunctions.sage test_s3_free_action_without_public_order`. |
| `test_s3_cofree_action_without_public_order` | `K=Sets(H).underlying_cofree_adjunction()`, C=K.right_adjoint(), ev=K.counit(S). For regular X and k:X→S with k(a*b)=1 and zero on the other five stated group elements, set `v=K.mor_set_isomorphism_forward(k,X)` and t=v(e). Require 64 cofree points, `ev(a·(b·t))=1`, `ev(b·(a·t))=0`, `a·(b·t)=(a*b)·t`, inverse transpose v=k and both triangles. For the swap s, require `C(s)*v=transpose(s*k)`, `ev((a*b)·C(s)(t))=0`, and `ev((b*a)·C(s)(t))=1` | Constructing K reaches the cofree `finite_ordered_set(H)` and raises the same explicit admission error. Run `just test-file tests/groups/test_group_adjunctions.sage test_s3_cofree_action_without_public_order`. |
| `test_free_cofree_private_layout_comparisons_preserve_public_maps` | Exercise both stated native private layouts through the real constructors. The free comparison sends each actual `(g,s)` point to the same `(g,s)` under the second layout; the cofree comparison has identical public evaluation at every one of the six g. Verify bijectivity on the actual 12/64 points, equivariance, unit/counit and swap-map naturality, and the two transpose round trips after comparison | The baseline lacks admitted construction at both callers, so the exact failure is one of the two identified ordering errors, not a changed public FiniteOrderedSets contract. Run `just test-file tests/groups/test_group_adjunctions.sage test_free_cofree_private_layout_comparisons_preserve_public_maps`. |

The action equations use ordinary left multiplication and
`(g·t)(h)=t(h*g)`. Thus a*b and b*a are distinguished by the declared k without
depending on a representation index. Native test access to layout selection
changes only that private representation input; it does not replace an action,
adjunction, comparison or expected mathematical output with a test double.

The free k has its actual target U(X), and the cofree k has its actual source
K.left_adjoint()(X); use points of those selected carriers. The two free triangle
checks are `J.counit(F(S))*F(J.unit(S))=id(F(S))` and
`U(J.counit(X))*J.unit(U(X))=id(U(X))`. For V=K.left_adjoint(), the cofree checks
are `K.counit(V(X))*V(K.unit(X))=id(V(X))` and
`C(K.counit(S))*K.unit(C(S))=id(C(S))`. The inverse transpose assertion is
`K.mor_set_isomorphism_inverse(v,S)=k`, with exactly those endpoints.

#### N3 controls

Keep the actual admitted parents
`M1=Modules(ZZ)(ZZ.quotient_ring(ZZ.ideal(1)))`, M2 with ideal(2), and M4 with
ideal(4). Use their selected generator label from `module_generating_set()`
and actual `module_generator`; never replace them by direct-sum stand-ins.
Define `J=Modules(ZZ).symmetric_algebra_adjunction()`, F=J.left_adjoint(),
U=J.right_adjoint(), A4=F(M4), A2=F(M2), u4=J.unit(M4), u2=J.unit(M2),
a=u4(M4(1)), b=u2(M2(1)). Actual linear maps red:M4→M2 and ins:M2→M4 send
their chosen1 to1 and2 respectively and pass the existing checked admission.

| Case in `tests/modules/test_powers.sage` | Fixed public equations and endpoints | Initial observation / command |
| --- | --- | --- |
| `test_chosen_quotient_module_zero_predicate_and_positive_powers` | M1.is_zero() is True; M2/M4.is_zero() are False. All selected positive degree2 powers of M1 are zero; degree 0 remains the selected `ZZ.regular_module()`. Preserve original ring/module/frame/cover endpoints. On M2, Sym² and tensor² have order2; Γ²,Γ³,Γ⁴ have orders4,2,8. Keep all existing finite-free rank tests | Reproduce the missing public `is_zero` at `_presented_degree_power` on the actual admitted quotient parent and retain its exact native exception/stack; the expected failure is that missing-interface call (an `AttributeError` naming `is_zero`), not an arbitrary suite failure. Run `just test-file tests/modules/test_powers.sage test_chosen_quotient_module_zero_predicate_and_positive_powers`. |
| `test_symmetric_quotient_cover_and_generator_unit_keep_selected_endpoints` | Set q4=M4.framing_morphism() and pi4=A4.algebra_presentation_morphism(). Require q4.codomain() is M4, pi4.codomain() is A4, pi4.domain() is A4.presentation_ring() and is F(q4.domain()); `pi4=F(q4)` and `U(pi4)*J.unit(q4.domain())=u4*q4`. For each actual module generator x, `A4.homogeneous_component(u4(x),1)=x` and `A4.from_graded_piece(1,x)=u4(x)`. Require 4a=0, 2a≠0, 2b=0, b²≠0 and 2a²≠0 | Add this missing control; baseline test_powers.sage does not already cover it. The initial run records the actual missing-zero or selected-endpoint failure at its real owner, and the fixed equations remain unchanged. Run `just test-file tests/modules/test_powers.sage test_symmetric_quotient_cover_and_generator_unit_keep_selected_endpoints`. |
| `test_cyclic_symmetric_maps_and_transposes_preserve_selected_quotients` | f=F(red),g=F(ins): f(a)=b,g(b)=2a,f(a²)=b²,g(b²)=0; gf(a)=2a,fg(b)=0 and gf=F(ins*red). For r=red.symmetric_power(2), i=ins.symmetric_power(2), require i=0,r≠0,r*i=0 and `U(f)*M4.symmetric_power(2).inclusion()=M2.symmetric_power(2).inclusion()*r`, likewise for g/i. Actual identity maps stay identities. Transpose the zero linear map M4→U(A2): its algebra map z sends a→0 and1→1, is not f, and `U(z)*u4=0`; transpose(u2*red)=f | New missing native control, preserving actual map endpoints and all existing cases. Run `just test-file tests/modules/test_powers.sage test_cyclic_symmetric_maps_and_transposes_preserve_selected_quotients`. |
| `test_cyclic_divided_maps_products_and_reduction_inclusion` | D4=Γ²M4,D2=Γ²M2; x4=γ₂(1),x2=γ₂(1). Require orders8 and4,8x4=0,4x4≠0,4x2=0,2x2≠0. For dr=red.divided_power(2),di=ins.divided_power(2), require di(x2)=4x4,dr(x4)=x2,drdi(x2)=0,didr(x4)=4x4,didr=Γ²(ins*red), and Γ²(id)=id. Native public `divided_power_element` gives γ₂(0)=0,γ₂(2)=4x4; actual `divided_power_product` gives γ₁(1)γ₁(1)=2x2 | New missing native control; no symmetric-square or invariant-tensor replacement. Run `just test-file tests/modules/test_powers.sage test_cyclic_divided_maps_products_and_reduction_inclusion`. |
| `test_nonlinear_divided_square_generator_is_rejected_at_linear_admission` | With M2,D2 above, attempt `M2.Mor(D2)({label:x2},check=True)`. The relation2·1=0 maps to2x2≠0; assert that explicit inequality first. Admission raises `ValueError` containing `generator images do not define a linear map` and `not to 0` before any derived transport | Extend the actual ModuleMor relation-validator case, not an interpreter error. Run `just test-file tests/modules/test_powers.sage test_nonlinear_divided_square_generator_is_rejected_at_linear_admission`. |
| `test_nonannihilating_symmetric_extension_is_rejected_at_linear_admission` | B=F(ZZ**1), target U(B); attempt `M2.Mor(U(B))({label:B.one()},check=True)`. Assert 2·B.one()≠0 first; the same actual relation validator raises the stated ValueError before an algebra transpose can be invoked | New explicit negative case; preserve the original public linearity condition. Run `just test-file tests/modules/test_powers.sage test_nonannihilating_symmetric_extension_is_rejected_at_linear_admission`. |

For the cyclic checks, the native relation presentation gives
Sym²(ZZ/m)=ZZ/m and Γ²(ZZ/m)=ZZ/gcd(m²,2m); inserting m=2,4 gives the fixed
orders above. Scaling the generator by2 scales its degree2 image by4, which
explains both inclusion-map expectations. The linear-admission negatives
follow directly because a linear map must send2·1=0 to zero. These are the
declared public equations, not values inferred from a native test run.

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
[formal-top]: https://github.com/dzackgarza/lean-categories/blob/eb5fa42b134265adb02d4068c8aff4699bb658dd/specs/001-catalogue-inputs-for-the-cas/tasks.md
[formal-actions]: https://github.com/dzackgarza/lean-categories/blob/eb5fa42b134265adb02d4068c8aff4699bb658dd/specs/009-algebraic-category-catalogue/tasks.md
[formal-powers]: https://github.com/dzackgarza/lean-categories/blob/eb5fa42b134265adb02d4068c8aff4699bb658dd/specs/009-algebraic-category-catalogue/tasks.md
[leaf-top]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/9a06953d6333339b2db5cf2293b88c0c07c82f40/specs/082-topological-spaces/tasks.md
[leaf-actions]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/9a06953d6333339b2db5cf2293b88c0c07c82f40/specs/074-group-actions-sets/tasks.md
[leaf-powers]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/9a06953d6333339b2db5cf2293b88c0c07c82f40/specs/075-associative-unital-algebras/tasks.md
[native-topology]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/topological_spaces.py
[native-actions]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/functors/g_sets.py
[native-modules]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/pure/modules.py
[native-powers]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/powers.py
[native-free-algebras]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/functors/free_algebras.py
[native-linear]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/module_morphisms/module_morphisms.py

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
