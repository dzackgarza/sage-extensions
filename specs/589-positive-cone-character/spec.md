# Feature Specification: Positive-cone character allocation completion

Authority: [#288](https://github.com/dzackgarza/sage-extensions/issues/288), source revision `4d80ba307e7c2e70d18fb06dd75703bc5ad3eb16`, issue reopened 2026-12-14 and later closed completed with its checklist at 2026-12-19T04:44:04Z. The original issue retains its complete acceptance.

**Feature Branch**: `589-positive-cone-character`  
**Created**: 2026-12-19  
**Status**: Draft (Lorentzian repair and source-authority checklist/closure delivered; planning and durable record outstanding)  
**Input**: #288 acceptance and ordinary allocation refusal `c4231b6a` (`Authority` matches `[]`).

This feature supplies #288's missing Authority-linked planning record while preserving the exact Lorentzian component operation and the separate type-IV real-spinor-norm route. It repeats no implementation and signs no allocation. The ordinary allocator still selects only open work; closed #288 is verified through its Authority record and terminal state, never represented as a fresh open-issue assignment.

## Design rationale

The #588 spec establishes the Authority-linked planning convention; #357 establishes the issue-body checklist and durable result with per-clause evidence. Existing repair `67c96ef3ebd942d06262f7f63da50ff7ecf6696d` reads finite signature counts as integers and supplies the two unchanged Lorentzian tests.

The Coble problem is not a two-component cone problem. Gritsenko–Hulek–Sankaran (GHS), arXiv:0810.1614 §1 eq. (2), defines O+ by the real spinor norm with reflection factor −(v,v)/2. Oguiso–Yu, arXiv:1807.09452v3 §5, defines the distinct (1,n) positive-cone component stabilizer. In type-IV signature (2,9), the positive-norm vector locus deformation-retracts to S1 and is connected; its component action cannot yield a nontrivial permutation character. The norm-2 reflection is integral, fixes the discriminant class and has nontrivial real-spinor-norm sign although that connected locus admits no nontrivial component-permutation character. #286 alone owns the Coble subgroup/orbit acceptance.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Evaluate the Lorentzian component operation (Priority: P1)

On hyperbolic plane U, a caller tests reflection in `e+f`, which exchanges cone components, and reflection in `e-f`, which preserves them. `preserves_positive_cone()` returns False and True respectively. `component_character()` is multiplicative, evaluates nontrivially on the exchange and trivially on preservation, and its kernel is `positive_cone_subgroup()`. Independently, GHS real spinor norm returns −1 on the exchange and 1 on preservation, establishing that these are independent computations.

**Why this priority**: These are the exact locally affected public operations and unchanged acceptance tests.

**Independent Test**: Run the original `test_positive_cone_character_and_real_spinor_norm_are_independent_computations` and `test_the_component_character_is_multiplicative_and_cuts_out_the_cone_subgroup` at the final revision, assertions unchanged.

**Acceptance Scenarios**:

1. **Given** U and the two reflections, **When** cone preservation is evaluated, **Then** exchanging returns False and preserving returns True.
2. **Given** the character, **When** evaluated on exchange, preservation and their negation product, **Then** it is multiplicative, has exchange outside its kernel and preservation inside, and distinguishes the cone character from determinant.
3. **Given** a lattice outside Lorentzian signature (1,n), **When** either cone operation is called, **Then** the existing signature guard refuses rather than inventing a component action.
4. **Given** the same two reflections, **When** GHS real spinor norm is evaluated, **Then** returns −1 on the exchange and 1 on preservation, separate from the cone operation.

### User Story 2 - Re-evaluate ordinarily after planning (Priority: P1)

The unmodified ordinary OpenMath cycle applies its usual next-open selection and task, prerequisite, authority and run-state checks after this feature is published. Separately, the #288 Authority query verifies the repaired planning input. Because #288 is now closed completed, the ordinary cycle cannot return a new #288 readiness decision; its actual next-open or no-open result is retained without substitution.

**Why this priority**: The actual allocator defect is a missing planning input, not a missing lattice implementation.

**Independent Test**: At accepted planning revision, verify the unique #288 Authority feature, let the next ordinary cycle produce its actual fresh next-open or no-open decision, and compare that evidence with the sealed commission's #288-specific expectation through the native reconciliation gate.

**Acceptance Scenarios**:

1. **Given** the earlier `[]`, **When** this feature is published, **Then** the head Authority enumeration returns exactly this feature for #288.
2. **Given** the next ordinary cycle, **When** it computes readiness, **Then** it binds the actual next open assignment, reports another genuine unmet field, or reports no open work, without a custom override, a fabricated #288 decision or a ready claim.

### User Story 3 - Restore acceptance and closure evidence (Priority: P1)

The existing source-authority checklist is copied to durable `results/issue288-acceptance.md`, covering the Lorentzian public calls, unchanged tests, signature guard repair, checklist restoration and distinct type-IV boundary. Original acceptance items are ticked only against genuine test/run/commit and the completed issue edit/readback; no second issue mutation is requested.

**Why this priority**: The source-authority checklist and closure are already complete, while the durable record remains absent; allocator visibility is not closure and no second close is needed.

**Independent Test**: Compare both checklist copies against all original clauses and the later mathematical correction, run final U tests on the published SHA, and obtain native independent delivery review.

**Acceptance Scenarios**:

1. **Given** the original issue/reopening and later closed-completed state, **When** the durable checklist is written, **Then** it includes all public results, both named unchanged tests, the repair route, checklist clause and the explicitly separate type-IV operation without claiming #286 completion.
2. **Given** unperformed final tests, publication or native review, **When** evidence is missing, **Then** those obligations stay open in the native run, not marked successful in the durable checklist. **Given** the already completed source-authority checklist, **When** it is reused, **Then** no second issue mutation or second close is requested.
3. **Given** final regression and independent review pass on the published SHA, **When** the checklist and already completed closure are verified, **Then** no second close or later durable-file edit occurs.

### Edge Cases

- Non-Lorentzian inputs retain explicit signature refusal; type-IV connected locus is never misread as two components.
- Historical `Cardinalities.parent_class.one` is repaired via `is_finite()` and integer conversion, not by removing the guard or hiding errors.
- Missing evidence of the existing issue-write/readback leaves native work blocked; no second mutation is used to manufacture that evidence.
- A dependent split task is never bound before its prerequisite; combined T001 avoids that cycle.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: This feature MUST carry one Authority link to #288 and preserve the full original issue, reopening and later domain correction.
- **FR-002**: On admitted Lorentzian lattices, `component_character()` MUST return the positive-cone component permutation character whose kernel is `positive_cone_subgroup()`, and `preserves_positive_cone()` MUST return a Boolean.
- **FR-003**: The two original test names and their assertions MUST remain unchanged and MUST pass on final main. U exchange/preserve outputs, multiplicativity, membership and independent GHS real-spinor-norm values establish mathematical content, not just absence of errors.
- **FR-004**: The signature guard MUST remain restricted to (1,n), with finite signature entries converted after `is_finite()`, as delivered by `67c96ef3ebd942d06262f7f63da50ff7ecf6696d`; no deletion or error concealment is introduced.
- **FR-005**: Type-IV Coble MUST use the separate GHS real-spinor-norm operation with its normalization and appropriate discriminant row under #286. The connected positive-vector locus MUST NOT be used as a fictitious two-component character, and #286 is not certified by this feature.
- **FR-006**: The unchanged next ordinary allocator MUST recompute readiness for its actual next open work unit, or report no open work. The unique #288 Authority record and closed-completed state MUST be retained alongside that output. This feature supplies no allocation token, custom scheduler, domain, synthetic closed-issue decision or ready result.
- **FR-007**: #288 MUST retain its completed issue-body checklist and receive `results/issue288-acceptance.md`, covering every original acceptance/checklist clause and the corrected type-IV boundary, with each durable check tied to genuine evidence at landing.
- **FR-008**: One combined exact owner-sdd T001 with positional `dzackgarza/sage-extensions#288` binds once. It reuses the completed source-authority issue edit/readback and publishes only the durable original checklist; no second issue mutation, credential, T002, finished-run scope rebind or future workflow checkbox is introduced.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The two unchanged Lorentzian tests pass on final main and the signature guard and independent real-spinor-norm comparison remain intact.
- **SC-002**: Head Authority enumeration after publication returns this one feature for #288 instead of `[]`.
- **SC-003**: The next ordinary allocator produces a fresh evidence-backed next-open or no-open decision, including any honest remaining not-ready diagnosis; no result for closed #288 is fabricated.
- **SC-004**: #288 and `results/issue288-acceptance.md`, once delivered, contain all original clauses and the corrected type-IV boundary with deciding public evidence, and final independent review agrees that tested SHA is published before native delivery verifies the existing closed-completed state.

## Assumptions

- Existing public code is retained because both original tests pass; this planning run authorizes no rewrite or #286 certification.
- The completed source-authority issue edit/readback and closed-completed checklist are established; no second native editor or credential is required.
- No new runtime timing, performance, retry, UI, accessibility, migration, data collection or compliance requirement is added.
- #286 and other non-Lorentzian operations remain separate, and unrelated lattice work is not changed.

## Coverage decisions

- **Roles/states**: Sage caller, ordinary allocator and the already completed source-authority edit are separate. Planning, allocation, T001, native review and verification of the existing closure are distinct states.
- **Identity/data**: U and its exact two reflections are fixed; #288 has exactly one Authority feature; type-IV remains owned by #286.
- **Failures/conflicts**: Non-Lorentzian guard, empty Authority query, missing evidence of the completed issue-write and provider/binding cycles have explicit outcomes. The one combined T001 owns only the new durable checklist and consumes the completed issue write/readback.
- **Security/privacy**: No new data exposure or issue mutation exists in T001; the completed source-authority mutation is reused through its recorded readback.
- **Rejected alternatives**: Test weakening, guard deletion, type-IV cone confusion, bare allocation bypass, reimplementation, scheduler/authentication invention and dependent split tasks are rejected.
- **Terminology**: “Allocator visibility” is not closure; “delivered” means tested and published; the two-component positive-cone character exists only in Lorentzian signature; in type-IV signature (2,9), the connected positive-vector locus admits no nontrivial component-permutation character.
