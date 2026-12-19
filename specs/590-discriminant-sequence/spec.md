# Feature Specification: Discriminant sequence allocation completion

Authority: [#309](https://github.com/dzackgarza/sage-extensions/issues/309), source revision `66d5f61947f8c7413c265941d601bb63058a535f`, issue closed completed 2026-12-18T20:10:40Z with its acceptance checklist and durable record `results/issue309-acceptance.md` published in `514f1732c912da91fee201fc3eb2b9c45705779d`. The original issue retains its complete acceptance.

**Feature Branch**: `590-discriminant-sequence`

**Created**: 2026-12-19

**Status**: Draft (mathematical repair and acceptance/closure checklist already delivered; Authority-linked planning representation outstanding)

**Input**: #309's discriminant-sequence contract and the ordinary allocation refusal from `584d95cb`: zero head `spec.md` files had an `Authority:` line for [#309](https://github.com/dzackgarza/sage-extensions/issues/309).

This feature supplies #309's missing Authority-linked planning record while preserving the existing public `L.discriminant_sequence_data()` operation, its finite/infinite cardinality contract and its four public tests. It repeats no implementation, no issue mutation and no second close: #309 is already closed completed and `results/issue309-acceptance.md` is already published. The next ordinary allocator re-evaluates its actual next-open or no-open work; closed #309 is never represented as a fresh open-issue assignment.

## Design rationale and precedent

The #588 feature establishes the repository's `Authority:` planning convention, and the #288 remediation `specs/589-positive-cone-character` (published in `f7f8a574a51de4741072641da5702c4eb245df4f`, T001 executed in `d2e2e9d0ea90fb1d7b44f87e7130c2ca326e3cdc`) is the direct precedent for an Authority-linked planning feature after an empty Authority refusal on an already closed-completed issue. The #357 acceptance record `results/issue357-acceptance.md` establishes the durable checklist convention that #309's `results/issue309-acceptance.md` follows.

Sage's documented `FinitelyPresentedGroup.cardinality()` returns an integer for a finite group and `+Infinity` for an infinite one through the same operation; its combinatorics tutorial explains why Python `len()` cannot replace general cardinality. Correspondingly this feature preserves the lattice's actual infinite cardinal and introduces no sentinel, string, conversion mode or error handler.

The ordinary allocation journey starts with the recorded empty Authority query, continues through independent planning review and publication of this feature, and ends with an unmodified later allocation cycle evaluating its actual next open assignment or reporting no open work. That cycle may report another genuine unmet field; this feature manufactures no `ready` verdict for closed #309 and adds no scheduler.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Read true kernel cardinality (Priority: P1)

A mathematician constructs `L = Lattices(ZZ)("U") + Lattices(ZZ)("U")` and invokes the existing public no-argument `L.discriminant_sequence_data()`. They receive the existing discriminant-action record, with trivial discriminant/action data and `kernel_order` equal to the actual cardinality of the kernel, $\aleph_0$, represented as the owned infinite cardinal and not converted to `int`. Repeating the operation has no setup, mode selection, recovery conversion or changed result schema. Switching to finite controls preserves integer kernel orders.

**Why this priority**: This is #309's mathematical purpose; it is already delivered and must not be displaced or weakened by the allocation repair.

**Independent Test**: Call the public operation on `U + U`, `<2>`, and `U`; check the discriminant fields and the kernel cardinality directly against the corresponding orthogonal-group cardinalities.

**Acceptance Scenarios**:

1. **Given** `L = U + U`, **When** `L.discriminant_sequence_data()` returns, **Then** `discriminant_factors == []`, `discriminant_group_order == 1`, `image_order == 1`, `mm_trivial is True`, `image_normal is True`, and `kernel_order == L.orthogonal_group().cardinality()` with `kernel_order.is_finite() is False`.
2. **Given** `L = <2>`, **When** the public operation returns, **Then** `discriminant_factors == [2]`, `image_order == 1`, and `kernel_order` is the integer `2`, satisfying `kernel_order * image_order == |O(L)|`.
3. **Given** the indefinite hyperbolic plane `U`, **When** the public operation returns, **Then** its kernel order is the integer `4`, demonstrating that indefiniteness alone does not imply an infinite orthogonal group.
4. **Given** the historical pre-repair revision `bed77fdde5adf2d7e89a369900f0797130db1938`, **When** the unchanged public regression is evaluated there, **Then** the retained evidence records `TypeError: cannot convert infinite cardinal ℵ_0 to integer`; at the delivered revisions the same unchanged public regression passes.

---

### User Story 2 - Re-evaluate #309 through ordinary allocation (Priority: P1)

The ordinary OpenMath cycle selects open work through the repository's own order and reads head features through their `Authority:` links. After publication the same head query that returned `[]` for #309 returns this one feature, and the next unmodified cycle computes its own actual readiness result.

**Why this priority**: This is the immediate allocation defect named by the owner and the reason the missing planning record is being established.

**Independent Test**: At the accepted planning revision, enumerate every head `specs/*/spec.md` `Authority:` line and verify exactly this feature links #309; then let the next ordinary allocator evaluate the actual next open assignment or report its real diagnostic without a custom override.

**Acceptance Scenarios**:

1. **Given** the previously empty #309 Authority query, **When** this feature is published, **Then** the same query finds this feature and no other #309 Authority-linked feature.
2. **Given** the published planning revision, **When** the next ordinary cycle runs, **Then** it binds the actual next open assignment, reports another genuine unmet field, or reports no open work, without a fabricated #309-specific readiness verdict.
3. **Given** closed-completed #309 and its existing checklist and durable record, **When** allocation state is evaluated, **Then** those records are retained alongside the actual allocator output and no second issue mutation or close is requested.

---

### User Story 3 - Preserve the delivered acceptance and closure record (Priority: P1)

The existing issue-body acceptance checklist and its durable copy `results/issue309-acceptance.md` remain complete and unchanged in scope. No post-planning execution unit or new durable record is invented; the delivered acceptance evidence is represented as already complete without reopening #309, narrowing an original clause, or requesting another issue write or close.

**Why this priority**: The reopening requirement was already satisfied by owner-sdd `182f7115` and published in `514f1732`; duplicating or re-closing it would be an unrelated mutation, while omitting the record would hide the deciding evidence.

**Independent Test**: Compare issue #309 and `results/issue309-acceptance.md` against every original mathematical clause, the finite controls and the checklist clause; confirm no unchecked item is represented as delivered and no source or test changed.

**Acceptance Scenarios**:

1. **Given** the delivered acceptance record, **When** the feature's planning documents refer to it, **Then** every original clause is represented without narrowing and each item cites its deciding public evidence.
2. **Given** the already completed issue write, readback and closure, **When** this feature is published, **Then** no second issue mutation, credential or close is requested and the existing state is verified as evidence.
3. **Given** the already delivered acceptance evidence, **When** the task document represents it, **Then** it is recorded as one already-complete task with resolved evidence and no open execution unit, new commission or new file is created.

---

### Edge Cases

- Infinite orthogonal groups must not be coerced to integers; indefinite lattices with finite orthogonal groups must not be forced into the infinite branch.
- An empty Authority query is repaired only by the actual published feature, not by altering allocator diagnostics or claiming a second scheduler.
- Closed #309 cannot be returned by the ordinary allocator as a fresh open assignment; the cycle's actual next-open or no-open result is retained, never replaced with a fabricated #309 verdict.
- The already published checklist and durable record are reused as providers; a missing second issue mutation is not treated as a missing acceptance item.
- Concurrent work is reconciled at the existing #309 records, never by creating a duplicate feature, issue or replacement close.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: This feature MUST carry exactly one `Authority:` link to issue #309 and MUST preserve all substantive requirements of that issue and its reopening correction.
- **FR-002**: The existing public `L.discriminant_sequence_data()` boundary MUST remain the mathematical consumer interface; no alternative operation, mode, sentinel, string result, indefinite-input rejection or hidden error handler is introduced.
- **FR-003**: For `U + U`, the public operation MUST return the finite discriminant fields listed in Story 1 and MUST return the actual infinite kernel cardinal, equal to `L.orthogonal_group().cardinality()` and answering `is_finite() is False`.
- **FR-004**: For finite orthogonal groups, the public operation MUST return the exact integer quotient `int(|O(L)|) // |image|`; `<2>` and `U` retain integer kernel orders `2` and `4`. The branch MUST be based on orthogonal-group finiteness, not on lattice indefiniteness.
- **FR-005**: The public regression MUST distinguish the historical public failure at `bed77fdde5adf2d7e89a369900f0797130db1938` from the unchanged passing public evidence at the delivered revisions; `3a7c64517e99f6825dc85cbecef6b727db1b9246`, `d462427f025ebae6adb0e4ef93706639c993f035` and `c0aaeab9595ad334f206a0b584e04bfd4a91aeee` are retained evidence, not authorization to repeat or weaken the repair.
- **FR-006**: The next ordinary allocator MUST be left to re-evaluate its actual next open or no-open work under the repository's normal order. This feature MUST NOT supply an allocation signature, bypass, replacement queue or precomputed ready verdict, and MUST NOT fabricate a fresh #309 allocation for closed #309.
- **FR-007**: Issue #309's existing complete acceptance checklist and `results/issue309-acceptance.md` MUST be preserved as the delivered evidence already published in `514f1732`, without narrowing any clause, without a second issue mutation or close, and without marking any unfinished item complete.
- **FR-008**: No post-planning execution unit MUST be required: the task document MUST represent the already published acceptance evidence and unchanged public regression as one already-complete task with resolved evidence, creating no open obligation, new commission, new file, source/test edit, issue mutation or scope rebind.
- **FR-009**: Downstream #280/#294 consumers retain their own acceptance. This feature MUST NOT replace their operations or expand into unrelated mathematical work.

### Key Entities

- **Discriminant-action record**: The existing dictionary returned by `L.discriminant_sequence_data()`. Relevant fields include discriminant factors, group order, image order, kernel order, `mm_trivial` and `image_normal`; its identity and schema are unchanged.
- **Authority-linked feature**: This specification, whose unique issue relationship permits the ordinary allocator to locate #309. Publication and independent planning approval are separate lifecycle states.
- **Delivered acceptance record**: Issue #309's checked checklist and its durable copy `results/issue309-acceptance.md`, with each item tied to its deciding public evidence; it is consumed, not rewritten.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A caller can invoke the unchanged public operation on `U + U` and read an infinite kernel cardinal, and on `<2>` and `U` and read integer kernel orders `2` and `4`, while the listed discriminant fields remain correct.
- **SC-002**: Enumerating Authority-linked head specifications after publication returns this one feature for #309, where the original refusal returned `[]`.
- **SC-003**: The next ordinary allocation cycle produces a fresh, evidence-backed result for its actual next-open or no-open work using the unchanged allocator, without a fabricated #309-specific verdict.
- **SC-004**: Issue #309 and `results/issue309-acceptance.md` remain complete with every original clause and evidence intact, the task document records that delivered evidence as complete with no open execution unit, and this planning run claims no fresh planning-revision test or independent delivery review.

## Assumptions

- The existing mathematical implementation is retained because its public regression already passes; this planning feature authorizes no rewrite.
- The existing acceptance checklist, durable `results/issue309-acceptance.md` and closed-completed state are already delivered evidence; no second issue write or close is requested.
- The repository's existing allocator, native runs and independent planning review process are the owners of allocation and execution; no parallel tracker is needed.
- No runtime timing limit, timeout, retry rule, performance target, load target, UI, localization requirement, migration or new compliance requirement is introduced because the request states none.

## Coverage decisions

- **Roles and states**: The mathematical caller, ordinary allocator and existing delivered acceptance evidence are distinguished above. Planning, allocation, task execution and closure are separate states.
- **Data and identity**: `U + U`, `<2>` and `U` are the required mathematical controls. One feature owns #309; no duplicate identity is allowed.
- **Interaction failures**: Infinite-cardinality conversion, finite-indefinite confusion, empty Authority discovery and closed-issue allocation have explicit outcomes. There is no new loading or accessibility surface.
- **External dependencies and conflicts**: The next ordinary allocator supplies fresh readiness evidence. The already completed issue write/readback and closure are reused; existing run ownership resolves overlapping work.
- **Security and privacy**: No new data collection, public exposure or issue mutation is introduced.
- **Rejected alternatives**: A second scheduler, unreviewed Authority-only bypass, reimplementation, new cardinality wrapper/mode, indefinite-input restriction, hidden exception, duplicate issue mutation or second close are rejected as unnecessary or contrary to the issue.
- **Terminology**: “Finite/infinite” describes orthogonal-group cardinality, not definiteness. “Allocator visibility” means feature discovery only, never issue closure. “Delivered” means tested and published evidence, not merely a checkbox or plan.
