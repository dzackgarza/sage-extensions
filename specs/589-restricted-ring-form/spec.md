# Feature Specification: Restricted-ring form allocation completion

Authority: [#293](https://github.com/dzackgarza/sage-extensions/issues/293), source revision `514f1732c912da91fee201fc3eb2b9c45705779d`, later closed completed with its checklist on 2026-12-18. The original issue retains its complete acceptance.

**Feature Branch**: `589-restricted-ring-form`  
**Created**: 2026-12-18  
**Status**: Draft (public repair and source-authority checklist/closure delivered; planning and durable record outstanding)  
**Input**: #293's restricted-ring form acceptance and ordinary allocation refusal `57121b6b` (`Authority` matches `[]`).

This feature restores #293's missing Authority-linked planning record while preserving the exact public boundary and completed issue checklist. It repeats no implementation or issue mutation and does not pre-sign a ready verdict. A genuine ordinary re-evaluation remains required. Ordinary selection remains open-only, so no synthetic closed-issue readiness result is created.

## Design rationale

The #588 specification establishes the Authority-linked planning convention; #357 and #288 establish durable per-clause acceptance copies with evidence. Existing repair `e20082afd07c95f9617f4a91adf239c297bfad60` supplies the public implementation and regression. The explicit regular module is a semantic comparison, not a substitute for the reported restricted-ring `V`.

The live #293 body independently records the accepted alternative: the original restricted-ring form answers `is_base_ring_valued() = True`, its public pairing agrees with the explicit regular-module form, and the historical coordinate-domain error no longer occurs. Its checklist and closed-completed state already exist. Repeating their edit or closure supplies no new capability; only the durable repository record is unfinished.

The ordinary allocator selects open work. After closure, it cannot return #293 through `itree next`. A later ordinary result must therefore be reported exactly as next-open, not-ready or no-open output, separately from closed-#293 Authority/terminal evidence. If the older sealed expectation specifically requires #293-specific ordinary output, native counterevidence/owner reconciliation is required instead of substituting another issue or fabricating success.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Evaluate the restricted-ring A2 form (Priority: P1)

A caller constructs `V = Modules(QQ).restriction_of_scalars(ZZ.fraction_field_map())(QQ)`, pairs the A2 Gram through the same public bilinear-hom boundary and asks `is_base_ring_valued()`. The permitted answer is either a `TypeError` naming the expected module or True. The delivered implementation returns True for the original `V` and for the explicit regular-module view, with equal public pairings.

**Why this priority**: This is #293's complete mathematical alternative; planning must not narrow it to False, require TypeError or hide the original boundary behind a substituted `V`.

**Independent Test**: Run the existing public `test_a_form_over_a_restricted_ring_reads_the_ring_s_regular_module` at the final revision. Confirm both answers are True and first-basis-vector pairings agree.

**Acceptance Scenarios**:

1. **Given** the original restricted-ring `V`, **When** the public A2 form is evaluated, **Then** it returns True rather than historical False or an unrelated coordinate-domain error.
2. **Given** the explicit regular-module construction, **When** its result and pairing are compared with the original `V`, **Then** both return True and their public pairings agree.
3. **Given** the original issue's ring-built `V`, **When** the permitted alternative is evaluated, **Then** the alternative implementation may either answer True or raise a `TypeError` naming the expected module. The delivered original call returns True; no universal non-module rejection rule is added.

### User Story 2 - Re-evaluate ordinary selection truthfully (Priority: P1)

After planning publication, the unmodified OpenMath cycle returns its actual next-open work unit, an honest remaining not-ready state or no-open result. Closed #293 cannot be returned by the open-only selector; its unique Authority record and closed-completed state are checked separately.

**Why this priority**: The original allocation failure was a missing Authority source, not missing mathematical code or a need for a scheduler.

**Independent Test**: At the accepted planning revision, verify the unique #293 Authority link and let the next unmodified allocator produce its actual next-open/no-open/not-ready result. Do not represent it as a #293 decision. Reconcile an older #293-specific expectation through native counterevidence rather than substitution.

**Acceptance Scenarios**:

1. **Given** refusal `57121b6b` returned `[]`, **When** this feature is published, **Then** head Authority enumeration returns exactly this feature for #293.
2. **Given** the next ordinary cycle, **When** it computes readiness for its actual next open work unit, **Then** it binds that assignment or reports an honest unmet field/no-open state, without a custom queue, override or synthetic #293 result.
3. **Given** an older sealed expectation for #293-specific ordinary output, **When** closure makes that output impossible, **Then** the native commission records counterevidence rather than silently narrowing, relabeling another issue or inventing a ready verdict.

### User Story 3 - Restore durable acceptance evidence (Priority: P1)

The completed source-authority issue checklist is mirrored to durable `results/issue293-acceptance.md`, citing the original invocation, accepted alternatives, True alternative, regular-module comparison and genuine public red/green evidence plus the completed source-authority readback. No second issue mutation is requested.

**Why this priority**: The reopening defect is already repaired by the existing checklist and closure; only the repository record remains absent, and Authority publication alone does not create it.

**Independent Test**: Compare the existing issue checklist and durable record against every original mathematical/checklist clause. Verify the public regression on the identical tested/published revision, obtain independent delivery acceptance and verify the existing closed-completed state without another close.

**Acceptance Scenarios**:

1. **Given** the original issue and reopening, **When** the durable checklist is written, **Then** it covers the exact `V`, both permitted outcomes, the delivered True comparison, no hidden numerical error and the checklist clause without narrowing.
2. **Given** missing issue-write/readback or publication evidence, **When** a clause is undecided, **Then** it remains open at its actual native owner; no unsupported item is ticked.
3. **Given** final verified delivery, **When** native review passes at the published SHA, **Then** existing completed checklist and closed-completed state are verified without another mutation, close or later durable-file edit.

### Edge Cases

- Wrong False or an accidental requirement of TypeError narrows the permitted alternatives.
- Substituting `QQ.regular_module()` for the original `V` evades rather than verifies the defect boundary.
- Missing evidence of the completed issue-write/readback leaves native work open; no second mutation manufactures it.
- Closed #293 cannot be returned by ordinary next-open selection; another issue's output cannot be substituted as its result.
- One combined exact T001 avoids prerequisite and finished-run rebind cycles.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: This feature MUST carry one Authority link to #293 and preserve the full issue, reopening and later completed-checklist state.
- **FR-002**: The exact original restricted-ring `V` and public bilinear-hom/form calls MUST remain the acceptance boundary. For that original `V`, either answer True or raise a `TypeError` naming the expected module. This is not a new rejection contract for arbitrary non-module inputs; the delivered original call answers True.
- **FR-003**: The delivered True answer MUST be checked against the explicit regular-module construction and equal public pairing, without treating that construction as the replacement input.
- **FR-004**: Existing commit `e20082afd07c95f9617f4a91adf239c297bfad60` and the public regression supply evidence, not permission to repeat implementation, restore False or hide numerical errors.
- **FR-005**: The unchanged next ordinary allocator MUST compute readiness honestly for its actual next open work unit or report no open work. Unique #293 Authority and terminal evidence MUST be retained separately. No allocation token, ready verdict, custom scheduler, substitute queue or synthetic closed-issue decision is supplied; a stale #293-specific expected output uses native counterevidence.
- **FR-006**: #293 MUST retain its completed issue-body acceptance/closure checklist and receive durable `results/issue293-acceptance.md`, covering every original clause and the checklist clause, with no premature ticks.
- **FR-007**: One combined exact T001 native execution unit MUST reuse the completed source-authority checklist/readback and publish only the durable checklist. It binds once; it does not request another editor, issue mutation or close, split provider/checklist tasks, rebind a finished exact run or duplicate an existing owner.
- **FR-008**: lattice-database cards and separate #304 are outside this feature's certification and repair scope, while the original #293 consumer meaning remains binding.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The public test returns True for the original `V` and regular-module construction and confirms equal public pairings at the final revision.
- **SC-002**: Head Authority enumeration after planning publication returns this feature for #293 instead of `[]`.
- **SC-003**: The next ordinary allocator returns a fresh next-open/no-open/not-ready result, with no result fabricated for closed #293; any stale #293-specific expected output is reconciled rather than claimed delivered.
- **SC-004**: #293 and `results/issue293-acceptance.md`, once delivered, contain all original clauses and the checklist clause with deciding public evidence; independent review verifies identical tested/published SHA and the existing closure without another close.

## Assumptions

- Existing public code is retained because the original regression already passes; this planning authorizes no rewrite.
- The completed source-authority issue edit/readback and closed-completed checklist are established; no second native editor, issue mutation or close is required.
- #293's ordinary next-open result is necessarily distinct from a #293-specific readiness decision after closure.
- Cards, #304, unrelated lattice work, performance targets, timeouts, retries and new interfaces are outside scope.
- No new data collection, UI, accessibility surface, migration or compliance requirement is introduced.

## Coverage decisions

- **Roles/states**: Sage caller, ordinary allocator and completed source-authority edit are separate. Planning, ordinary allocation, T001, native review and existing-closure verification are distinct states.
- **Identity/data**: Original `V`, A2 Gram and regular-module comparison are fixed. This is the only #293 Authority feature and #293 is closed completed.
- **Failures/conflicts**: Historical False/error, substitute input, empty Authority query, missing completed-readback evidence and stale allocator/provider expectations have explicit outcomes.
- **Security/privacy**: No new data exposure or issue mutation occurs in T001; actual final issue body/readback is reused as evidence.
- **Rejected alternatives**: Reimplementation, input substitution, mandatory TypeError, bare Authority bypass, second scheduler/editor/close, and duplicate or rebound native ownership are rejected.
- **Terminology**: Allocator visibility is not closure; delivered means tested and published; the regular module is a comparison, not a replacement for `V`; next-open output is not a #293-specific readiness decision.
