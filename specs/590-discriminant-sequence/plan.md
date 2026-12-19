# Implementation Plan: Discriminant sequence allocation completion

**Branch**: `590-discriminant-sequence` | **Date**: 2026-12-19 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/590-discriminant-sequence/spec.md`

## Summary

Preserve the delivered public `L.discriminant_sequence_data()` implementation and its four public tests, and publish an independently reviewed Authority-linked #309 feature so the head Authority query that returned `[]` resolves it. Then require a fresh ordinary allocator result without pretending closed #309 can be selected. All #309 acceptance evidence is already published (`results/issue309-acceptance.md`, commit `514f1732`), so no post-planning execution unit, new commission or new record is invented: the task document carries one already-complete evidence task and no open obligation. Do not rewrite the mathematical code, repeat the checklist delivery, request a second issue mutation or close, split provider/checklist tasks, rebind an exact finished run, or fabricate a #309-specific readiness verdict.

## Technical Context

**Language/Version**: Existing Sage 11.0.rc0 `.sage`/Python library and tests.

**Primary Dependencies**: Existing `L.discriminant_sequence_data()` public operation; four unchanged tests in `tests/lattices/test_the_discriminant_sequence_of_an_indefinite_lattice.sage`; `results/issue309-acceptance.md` and issue #309's checked checklist; shared Spec Kit/OpenMath ordinary allocator.

**Storage**: Existing issue body, durable acceptance record and this feature's planning files. No database or parallel tracker.

**Testing**: Existing `just test-file tests/lattices/test_the_discriminant_sequence_of_an_indefinite_lattice.sage` recipe for any actual rerun (not claimed as performed by this planning run; direct original public calls when the preparser wrapper cannot collect); direct comparison of the delivered checklist with all original clauses; the next unmodified ordinary allocation evaluation. No fresh planning-revision test or delivery review is claimed.

**Target Platform**: Existing Linux/Sage/OpenMath environment.

**Project Type**: Mathematical software library with native planning and issue delivery.

**Performance Goals**: Not stated by the request.

**Constraints**: Preserve the public operation, original acceptance, existing native run ownership and ordinary allocator. No new mathematical implementation, scheduler, allocation token, post-planning record or issue mutation is introduced.

**Scale/Scope**: #309 only; the existing mathematical controls, its delivered acceptance record and the next ordinary allocation cycle; #280/#294 remain separate.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Owner and task order**: #309 and this feature own the work; planning precedes ordinary next-open/no-open re-evaluation. The single task record is already complete from delivered evidence; no open execution unit or commission is required. PASS.
- **Mathematical boundary**: The public `Lattice` method is retained; no raw-engine ingress, sibling implementation or new abstraction is added. PASS.
- **Tests and evidence**: The four existing public tests and independent mathematical cardinal identities are the acceptance. No test is weakened, no typed expectation replaces the mathematical oracle, and no checkbox is marked without evidence. PASS.
- **Independent planning**: Design and specification reviews are accepted/aligned; plan, task and contribution reviews occur at their native stages; planning does not substitute for allocation or implementation authorization. PASS.
- **Attribution and delivery**: Only this feature's planning files belong to this work. Pre-existing shared-checkout changes are excluded. The delivered historical evidence retains its existing tested/published revisions; this planning run claims no fresh final test or delivery review. PASS.
- **Frontier simplicity**: The only new product obligation is the missing Authority-linked planning record and the honest ordinary re-evaluation; no invented gates, approval services, queues, metrics, optional optimizations or runtime targets are planned. PASS.

Re-evaluation after Phase 1: data model, contract and quickstart preserve the same boundaries and introduce no new consumer or prerequisite. PASS.

## Project Structure

### Documentation (this feature)

```text
specs/590-discriminant-sequence/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── discriminant-sequence.md
├── checklists/
│   └── requirements.md
└── tasks.md             # Phase 2 output
```

### Source and evidence (repository root)

```text
src/sage_extensions/categories/lattice_orbit_invariants.py   # Existing owner; unchanged
tests/lattices/test_the_discriminant_sequence_of_an_indefinite_lattice.sage  # Existing public regression; unchanged
results/issue309-acceptance.md                              # Already published acceptance record; unchanged
specs/590-discriminant-sequence/                            # This planning unit
```

**Structure Decision**: Reuse the existing mathematical owner, public regression and published acceptance record. This planning unit changes only its own specification artifacts. No later product unit is planned.

## Execution order and commit boundaries

1. **Planning publication (this `plan_only` run).** Land `spec.md`, `checklists/requirements.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/discriminant-sequence.md` and `quickstart.md`, followed by the independently reviewed itree-v1 `tasks.md`. Independent planning approval names the actual reviewed revision. This commit supplies the allocator's missing feature/planning input, not implementation or closure.
2. **Ordinary re-evaluation and closed-issue reconciliation.** After publication the unmodified ordinary allocator computes readiness for the actual issue returned by `itree next`, or reports no open work. Retain that fresh output with the unique #309 Authority query and the recorded closed-completed #309 state. Closed #309 cannot be returned as the next open issue, so no #309-specific readiness verdict is fabricated. If another genuine field is unmet, the allocator's own diagnostic decides it.
3. **No post-planning execution unit.** The four public tests, the repair/regression commits, the checked #309 acceptance checklist and `results/issue309-acceptance.md` were all delivered before this feature (`514f1732`, `c0aaeab9`, `3a7c6451`, `d462427f`). No further product record, issue mutation or execution task is required; the itree-v1 task document records that delivered evidence as a single already-complete task and introduces no open obligation, no new commission and no new file. The next ordinary allocation cycle, not a newly invented unit, owns any genuinely open repository work.

**Providers and consumers**: All mathematical providers (`3a7c64517e99f6825dc85cbecef6b727db1b9246`, `d462427f025ebae6adb0e4ef93706639c993f035`, `c0aaeab9595ad334f206a0b584e04bfd4a91aeee`, `514f1732c912da91fee201fc3eb2b9c45705779d`, the unchanged public tests and `results/issue309-acceptance.md`) are ancestors of the planning baseline, so no new provider is missing. The recorded refusal `584d95cb`, the closed-completed #309 checklist and the allocator's ordinary result are providers to planning verification. Planning publication supplies the unique Authority input consumed by ordinary allocation. There is no cross-feature cycle or component retirement.
