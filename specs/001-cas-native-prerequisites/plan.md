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
| N1 / CAS T136 | `topological_spaces.py`: the stored-open query filters the whole power object; `subspace` first demands `domain.unstructured_set()` and then tests the largest witness | Admit the declared plain set mono, return stored opens, and form distinct inverse images of ambient opens. Obtain the underlying factor through the existing set-map `factor_through` production API, then its checked continuous Mor; preserve exact endpoints and inclusion equation. |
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

The existing continuations are separate production owners. This source audit does
not establish that they fail; T010 is the established missing public interface.
The independently callable controls below must determine their actual behavior
before any source repair. Each complete child qualifies its named public contract
at the existing owner; an already correct implementation is retained with the new
independent regression, rather than replaced merely to produce a code change.

| Child of T011 | Actual public path at the pinned source | Exact prerequisites and complete result |
| --- | --- | --- |
| T013: selected symmetric quotient and cover | `_symmetric_algebra_of` in [framed_free_algebras.py][native-framed-algebras] calls `_symmetric_algebra_on` with the actual `module.framing_source()`, then the existing quotient owner; [free_algebras.py][native-algebras] caches by that source module, and [algebras.py][native-presented-algebras] publishes the chosen projection | After T010: retain M4, its actual free cover, F(M4), selected relation 4x, projection and all coefficient endpoints. The cover-only selector does not invoke the still separately qualified unit/map path. |
| T014: free-algebra map, unit and Hom transposes | `_ModuleAlgebraFunctor._apply_morphism` extends public generator images; `_ModuleAlgebraAdjunction._unit_component` uses the actual degree-one generators; `Adjunction` derives Hom transposes in the existing functor owner | After T013: F(red), F(ins), pi4=F(q4), unit naturality and the zero/nonzero transpose equations hold. This selector uses algebra elements, not later degree-module maps. |
| T015: homogeneous relation quotients | [powers.py][native-powers] `_presented_degree_power`, `_symmetric_relations`, `_divided_relations` and `_divided_square` use the original selected finite presentation | After T010: exact symmetric/tensor and divided cyclic groups, their generator relations, source/degree and scalar ring are correct. This selector constructs no ambient inclusion or induced map. |
| T016: homogeneous inclusion and actual degree maps/products | `_PowerModuleParentMethods.inclusion` uses `from_graded_piece`; `_power_morphism` and the actual degree-two `_divided_square_morphism` preserve the chosen endpoints; `_divided_power_product` owns the product | After T014 and T015: the complete red/ins composition, graded inclusion squares and divided product/element equations pass. No reconstructed ambient algebra or replacement quotient is used. |
| T017: checked linear admission | [ModuleMor][native-linear] `_element_constructor_(...,check=True)` calls `validate_linearity`; `_check_selected_domain_relations` already raises the specified error for a decided nonzero relation image | After T013 and T015: the two exact invalid generator assignments are rejected before any derived transpose. Preserve this existing validator and its treatment of undecided premises. |

T011 closes only after all five complete children; T012 then publishes the whole
native prerequisite. The old task IDs and their full original obligations remain.
These are existing production paths with missing qualification controls, not a
claim that every listed implementation is defective. The controls and source
ownership decide a necessary repair; no executor-selected bundle of unrelated
owner changes remains.
These are observations of the source examined for planning, not evidence that any fix
has been implemented. Search and inspect the current owner and direct callers before
changing them; extend the sanctioned path instead of copying it into a new adapter.

## Milestones

| Milestone | Local tasks | May begin when | Complete when |
| --- | --- | --- | --- |
| N1: exact native finite topology operations | T001–T004 | Core gate; existing declared native finite topology/subspace contract and selected set mono | Actual open family, relabeled and empty subspaces, inclusion, continuous nonidentity factor and rejection controls pass native checks |
| N2: finite action construction without public ordering | T005–T008 | Core gate; existing declared native free/cofree action and adjunction contract | Free/cofree maps, components, transpose round trips, triangles and naturality pass on S3 before and after a private layout permutation |
| N3: admitted module powers with exact endpoints | T009–T012, with T011 children T013–T017 | Core gate; existing declared native finite-presentation and power contract on the selected zero/nonzero parents | Zero/nonzero quotient parents, fixed cover/quotient/unit and actual symmetric/divided degree maps pass the finite-free and integral native checks |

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

| Case and actual file | Fixed public input and expected result | Baseline distinction and command |
| --- | --- | --- |
| `test_stored_open_family_avoids_power_enumeration` in `tests/topology/test_topological_spaces.sage` | Construct S on points (0,1), opens (), (1,), (0,1); verify its public points first. The returned opens are exactly these three actual subsets with their inclusion maps. | The test-owned whole-power ranking/enumeration tripwire is installed only after valid construction. The existing `condition_set` traversal triggers it; stored-open construction must not. This is a dependency rejection control, not a claim about an ordinary two-point exception. Run `just test-file tests/topology/test_topological_spaces.sage test_stored_open_family_avoids_power_enumeration`. |
| `test_plain_set_subspace_admits_selected_mono` in `tests/topology/test_the_induced_topology_of_a_subspace.sage` | Y has points (0,1,2), opens (), (0,), (0,1), (0,1,2). J=`Sets()((0,1))`; construct the checked set mono j with j(0)=Y(1), j(1)=Y(0). `TopologicalSpaces().subspace(j)` must return B,i with opens (), (1,), (0,1), exact endpoints B→Y and those point values. | At the pinned source, `domain.unstructured_set()` is reached before the witness algorithm; plain J does not supply that topological engine method. Record this actual admission failure separately. Run `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage test_plain_set_subspace_admits_selected_mono`. |
| `test_relabelled_chain_subspace_has_exact_inverse_image_opens` in the subspace file | Use the same Y and values, but the mono source is the discrete topological space on (0,1), supplied as a checked set mono. It must give the identical three opens and exact selected inclusion as the plain-source case. | This source has `unstructured_set()`, so it reaches the old largest-witness algorithm: the candidate for the empty subset is {2}, which is not open. The topology constructor raises ValueError containing `must contain the empty set and the whole space`. Run `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage test_relabelled_chain_subspace_has_exact_inverse_image_opens`. |
| `test_empty_subspace_and_nonidentity_compatible_factor` in the subspace file | Empty plain-set mono into Y yields the empty space with its sole empty/full open. For B above and discrete D on (0,1,2), construct checked h:D→Y with values (Y(1),Y(0),Y(1)). Use the actual underlying set factor route specified below; it returns k:D→B with values (B(0),B(1),B(0)), exact endpoints and i*k=h. | Run the real factor operation, not a hand-written expected k. The earlier plain/topological-source failures remain separately identified. Run `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage test_empty_subspace_and_nonidentity_compatible_factor`. |
| `test_subspace_nonmonic_and_incompatible_factors_are_rejected` in the subspace file | A two-point map with both values Y(0) cannot supply a mono: checked `Sets().Mono` construction raises ValueError containing `not injective`. For the actual B inclusion, the continuous map from discrete D with values (Y(2),Y(0),Y(1)) has no factor; `factor_through` raises ValueError containing `does not factor through` and `not contained`. A mismatched target codomain is also rejected by the existing exact-endpoint check. | These are the production mono/factor admission paths. The repaired subspace entry also refuses a supplied map whose injectivity is not established; it cannot construct a purported subset from a nonmonic map. Run `just test-file tests/topology/test_the_induced_topology_of_a_subspace.sage test_subspace_nonmonic_and_incompatible_factors_are_rejected`. |
| Existing `test_the_identity_on_points_is_continuous_from_sierpinski_to_indiscrete_but_not_back` in the topology file | Preserve both existing Mor membership assertions. Also explicitly construct S→I with `check=True`; attempting the pointwise identity I→S with `TopologicalSpaces().Mor(I,S)(...,check=True)` must raise ValueError containing `not continuous`, since {1} pulls back to a nonopen singleton. | Membership alone does not test the checked constructor: its default is `check=False`. Run `just test-file tests/topology/test_topological_spaces.sage test_the_identity_on_points_is_continuous_from_sierpinski_to_indiscrete_but_not_back`. |

The production factor route uses only existing public operations in
[set_categories.py][native-sets]: create
`m=Sets().Mono(B,Y)(lambda p: i(p),check=True)`, call
`q=h.underlying_set_morphism().factor_through(m)`, then
`k=TopologicalSpaces().Mor(D,B)(q,check=True)`.
The constructor for a set mono takes a function on points; it does not silently
reparent a foreign arrow. The factor operation checks its common codomain,
injectivity and image containment and computes the inverse on the actual image.
Check all points, k's exact parents and i*k=h. Injectivity proves uniqueness.
This composes the production factor with the checked continuous constructor;
the subspace pair has no invented `.factor` method.

The tripwire substitutes no mathematical carrier, topology, action or result.
The old largest-candidate explanation in the existing subspace test docstring
must be replaced by the inverse-image condition, including duplicate preimages
and the empty open. The two source-admission cases remain separate selectors.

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
| `test_free_private_layout_comparison_preserves_public_maps` | Construct only the free adjunction under each stated layout. The comparison sends the actual (g,s) point to the same (g,s); verify its bijection on all 12 points, equivariance, the free unit/counit, both free transpose round trips and swap-map naturality. No cofree constructor is called. | This is T006's independent layout selector; its initial obstruction is only the free `finite_ordered_set(H)` caller. Run `just test-file tests/groups/test_group_adjunctions.sage test_free_private_layout_comparison_preserves_public_maps`. |
| `test_cofree_private_layout_comparison_preserves_public_maps` | Construct only the cofree adjunction under each layout. Compare public evaluation at all six g for each of its 64 actual points; verify the bijection, equivariance, cofree unit/counit, both cofree transpose round trips and postcomposition naturality. | This is T007's layout selector; it does not depend on a joint test to close its own contract. Run `just test-file tests/groups/test_group_adjunctions.sage test_cofree_private_layout_comparison_preserves_public_maps`. |
| `test_free_cofree_private_layout_comparisons_preserve_public_maps` | Exercise both stated native private layouts through the real constructors. The free comparison sends each actual `(g,s)` point to the same `(g,s)` under the second layout; the cofree comparison has identical public evaluation at every one of the six g. Verify bijectivity on the actual 12/64 points, equivariance, unit/counit and swap-map naturality, and the two transpose round trips after comparison | The baseline lacks admitted construction at both callers, so the exact failure is one of the two identified ordering errors, not a changed public FiniteOrderedSets contract. Run `just test-file tests/groups/test_group_adjunctions.sage test_free_cofree_private_layout_comparisons_preserve_public_maps`. |

T006 runs the free construction and free-layout selectors only. T007 runs the cofree
construction and cofree-layout selectors. T008 then runs the original joint comparison
and the full affected files, so a still-broken cofree constructor cannot block the
complete free-only acceptance.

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
| `test_chosen_quotient_module_zero_predicate_and_positive_powers` | M1.is_zero() is True; M2/M4.is_zero() are False. All selected positive degree2 powers of M1 are zero. Symmetric/exterior/divided degree0 is the actual `ZZ.regular_module()`; tensor degree0 is its selected structured tensor module, with the two checked public generator maps and inverse equations in the task-owned acceptance. Preserve original ring/module/frame/cover endpoints. On M2, Sym² and tensor² have order2; Γ²,Γ³,Γ⁴ have orders4,2,8. Keep all existing finite-free rank tests | Reproduce the missing public `is_zero` at `_presented_degree_power` on the actual admitted quotient parent and retain its exact native exception/stack; the expected failure is that missing-interface call (an `AttributeError` naming `is_zero`), not an arbitrary suite failure. Run `just test-file tests/modules/test_powers.sage test_chosen_quotient_module_zero_predicate_and_positive_powers`. |
| `test_symmetric_quotient_cover_and_generator_unit_keep_selected_endpoints` | Set q4=M4.framing_morphism() and pi4=A4.algebra_presentation_morphism(). Require q4.codomain() is M4, pi4.codomain() is A4, pi4.domain() is A4.presentation_ring() and is F(q4.domain()); `pi4=F(q4)` and `U(pi4)*J.unit(q4.domain())=u4*q4`. For each actual module generator x, `A4.homogeneous_component(u4(x),1)=x` and `A4.from_graded_piece(1,x)=u4(x)`. Require 4a=0, 2a≠0, 2b=0, b²≠0 and 2a²≠0 | Add this missing control; baseline test_powers.sage does not already cover it. The initial run records the actual missing-zero or selected-endpoint failure at its real owner, and the fixed equations remain unchanged. Run `just test-file tests/modules/test_powers.sage test_symmetric_quotient_cover_and_generator_unit_keep_selected_endpoints`. |
| `test_cyclic_symmetric_maps_and_transposes_preserve_selected_quotients` | f=F(red),g=F(ins): f(a)=b,g(b)=2a,f(a²)=b²,g(b²)=0; gf(a)=2a,fg(b)=0 and gf=F(ins*red). For r=red.symmetric_power(2), i=ins.symmetric_power(2), require i=0,r≠0,r*i=0 and `U(f)*M4.symmetric_power(2).inclusion()=M2.symmetric_power(2).inclusion()*r`, likewise for g/i. Actual identity maps stay identities. Transpose the zero linear map M4→U(A2): its algebra map z sends a→0 and1→1, is not f, and `U(z)*u4=0`; transpose(u2*red)=f | New missing native control, preserving actual map endpoints and all existing cases. Run `just test-file tests/modules/test_powers.sage test_cyclic_symmetric_maps_and_transposes_preserve_selected_quotients`. |
| `test_cyclic_divided_maps_products_and_reduction_inclusion` | D4=Γ²M4,D2=Γ²M2; x4=γ₂(1),x2=γ₂(1). Require orders8 and4,8x4=0,4x4≠0,4x2=0,2x2≠0. For dr=red.divided_power(2),di=ins.divided_power(2), require di(x2)=4x4,dr(x4)=x2,drdi(x2)=0,didr(x4)=4x4,didr=Γ²(ins*red), and Γ²(id)=id. Native public `divided_power_element` gives γ₂(0)=0,γ₂(2)=4x4; actual `divided_power_product` gives γ₁(1)γ₁(1)=2x2 | New missing native control; no symmetric-square or invariant-tensor replacement. Run `just test-file tests/modules/test_powers.sage test_cyclic_divided_maps_products_and_reduction_inclusion`. |
| `test_nonlinear_divided_square_generator_is_rejected_at_linear_admission` | With M2,D2 above, attempt `M2.Mor(D2)({label:x2},check=True)`. The relation2·1=0 maps to2x2≠0; assert that explicit inequality first. Admission raises `ValueError` containing `generator images do not define a linear map` and `not to 0` before any derived transport | Extend the actual ModuleMor relation-validator case, not an interpreter error. Run `just test-file tests/modules/test_powers.sage test_nonlinear_divided_square_generator_is_rejected_at_linear_admission`. |
| `test_nonannihilating_symmetric_extension_is_rejected_at_linear_admission` | B=F(ZZ**1), target U(B); attempt `M2.Mor(U(B))({label:B.one()},check=True)`. Assert 2·B.one()≠0 first; the same actual relation validator raises the stated ValueError before an algebra transpose can be invoked | New explicit negative case; preserve the original public linearity condition. Run `just test-file tests/modules/test_powers.sage test_nonannihilating_symmetric_extension_is_rejected_at_linear_admission`. |


### Independent zero-predicate and continuation selectors

All cases below are new tests in `tests/modules/test_powers.sage`; run each with
`just test-file tests/modules/test_powers.sage CASE`, substituting its exact name.
The original six N3 cases remain the full integration acceptance. These additional
selectors make each producer child decidable without invoking a later child.

| Exact CASE | Fixed independent acceptance | Owner |
| --- | --- | --- |
| `test_chosen_quotient_module_zero_predicate_retains_original_parents` | On the original M1/M2/M4 quotient-ring modules, the public predicates are True/False/False. The coefficient ring, module parent, selected presentation, framing source and framing morphism retain their actual identities; no degree module is constructed. | T010 |
| `test_chosen_presentation_zero_retains_unknown_generator_equalities` | Construct the admitted adic shear cokernel M below. Both public chosen-generator equalities to M.zero() are propositions with `ask(...) is Unknown`; the new public-category fallback, called directly as `ModulesWithChosenFinitePresentation.ParentMethods.is_zero(M)`, also remains such a proposition. Ordinary M.is_zero() preserves its existing represented Unknown answer. Every such proposition rejects Python Boolean conversion with TypeError matching `has no Python truth value`. No mock or fabricated equality implementation is used. | T010 |
| `test_zero_predicate_preserves_represented_pid_and_field_decisions` | For F=ZZ.free_module(("e",)), the cokernel of e↦e is zero and of e↦2e is nonzero. For G=QQ.free_module(("e",)), cokernel(id) is zero and cokernel(e↦0) is nonzero. Call their ordinary specialized is_zero methods; rank zero alone cannot identify the nonzero ZZ/2 case. | T010 |
| `test_zero_predicate_preserves_restricted_scalars_answers` | Along q=ZZ.Mor(QQ)(lambda z: QQ(z)), G.restrict_scalars(q) is nonzero and QQ.free_module(()).restrict_scalars(q) is zero. The former is not finitely generated over ZZ and must not acquire a finite-generator precondition. Restrict the adic shear M along ZZ.Mor(A)(lambda z: A(z)); its predicate delegates M's existing Unknown proposition without Boolean coercion. | T010 |
| `test_symmetric_selected_cover_projection_without_later_maps` | Construct A4=F(M4), q4 and pi4. Require the literal cover/projection endpoints in the original control, pi4(P.algebra_generator(label))=A4.algebra_generator(label) for the actual P=pi4.domain(), 4a=0 and 2a≠0 for that degree-one generator, and the same coefficient ring. This selector does not call J.unit, F(q4), a homogeneous degree-module inclusion or a degree-map method. | T013 |
| `test_symmetric_functor_unit_and_transposes_before_degree_maps` | Require pi4=F(q4), unit naturality and the degree-one component equations. For f=F(red), g=F(ins), require f(a)=b, g(b)=2a, f(a²)=b², g(b²)=0, gf(a)=2a, fg(b)=0 and gf=F(ins*red). The actual transpose of the zero linear map sends a→0 and 1→1, differs from f and has U(z)*u4=0; transpose(u2*red)=f. No symmetric_power/divided_power morphism or degree-two inclusion is called. | T014 |
| `test_cyclic_homogeneous_quotients_before_map_continuations` | Construct the actual selected powers and public presentation/projection chain in the task-owned acceptance. Check the exact relation images in the fixed table, their zero images under the original quotient projection, the actual quotient generators and their stated annihilation/nonannihilation. Check the distinct tensor-degree0 comparison and the literal symmetric/exterior/divided degree0 endpoint. Retain the M1 zero powers and all M2/M4 orders; no ambient inclusion or induced degree map is called. | T015 |
| `test_checked_linear_admission_preserves_admitted_and_unknown_maps` | The actual M2→Γ²M2 generator assignment 1↦2γ₂(1) passes check=True and has linearity_decision() is True. On the admitted adic shear M below, the actual generator assignment a↦a,b↦b has the source-grounded Unknown relation decision and the distinct not-known-linear checked rejection in the task-owned acceptance; neither False nor True may replace that proposition. | T017 |


The exact selected-presentation equations, tensor-degree0 comparison and checked
admitted/Unknown map oracles are task-owned acceptance in
[tasks.md](tasks.md#exact-selected-relation-and-projection-checks-for-t015).

The source-derived Unknown parent uses the existing [adic completion][native-adic]
and [chosen finite presentation][native-fpm] constructors:
`P=QQ.polynomial_ring(("x","y"))`,
`x=P.algebra_generator("x"); y=P.algebra_generator("y")`,
`A=P.adic_completion(P.ideal(x,y),precision=3)`,
`F=A.free_module(("a","b")); a=F.module_generator("a"); b=F.module_generator("b")`,
`f=F.Mor(F)({"a":a,"b":a+b}); M=f.cokernel()`.
The adic owner selects no represented relation submodule; the off-diagonal unit
precludes the diagonal shortcut. Thus each nonzero cover generator's relation
membership is unresolved in this declared representation. M is mathematically
zero: the displayed shear has inverse a↦a, b↦b−a. An unresolved computation
cannot therefore be replaced by False. This fixture tests the existing proposition
contract, not an undecidable mathematical theorem or a new adic capability.

The existing `sage_extensions.all` exports `ask`, `Unknown` and `Propositions`.
Use `assert statement in Propositions`, `assert ask(statement) is Unknown`
and the standard pytest TypeError assertion; [logic.py][native-logic] explicitly
forbids a proposition's Python truth value. Import the public category from
`categories.modules.pure.modules` for its direct fallback control. These are
source-grounded future controls; no execution or passing result is asserted.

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

[native-framed-algebras]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/algebras/framed_free_algebras.py
[native-algebras]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/algebras/free_algebras.py
[native-presented-algebras]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/algebras/algebras.py
[native-sets]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/sets/set_categories.py
[native-fpm]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/modules/framed/finitely_generated/finitely_presented_modules.py
[native-adic]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/categories/rings/commutative_algebra.py
[native-logic]: https://github.com/dzackgarza/sage-extensions/blob/4b79a1d41ecc6378992c3e02cd20cb5bb0be5fc5/src/sage_extensions/logic.py
