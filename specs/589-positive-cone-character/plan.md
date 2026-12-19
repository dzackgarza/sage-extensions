# Implementation Plan: Positive-cone character allocation completion

**Branch**: `589-positive-cone-character` | **Date**: 2026-12-19 | **Spec**: [spec.md](spec.md)

## Summary

Preserve the delivered Lorentzian component operation and independent GHS real-spinor-norm route. Publish an independently reviewed Authority-linked #288 feature and require a fresh ordinary next-open or no-open allocation result without pretending closed #288 can be selected. Then use one exact owner-sdd T001 that reuses the completed source-authority issue checklist and readback to publish only the durable acceptance record. Reconcile the sealed #288-specific allocator expectation through the native commission gate, never through a fabricated result. Do not rewrite the code, treat type IV as a two-component problem, split provider/checklist tasks, rebind an exact finished run, request another issue mutation or close it again.

## Technical Context

**Language/Version**: Existing Sage 11.0.rc0 `.sage`/Python library and tests.

**Primary Dependencies**: Existing positive-cone, real-spinor-norm and lattice public operations; two unchanged U regressions at `tests/lattices/test_definite.sage`; #288, `results/issue288-acceptance.md`; shared Spec Kit/OpenMath ordinary cycle.

**Storage**: Existing issue body, durable result and this feature's planning files. No parallel tracker/database.

**Testing**: Existing `just -f ~/ai-review-ci/justfiles/sage.just -d . sage-pytest-focus tests/lattices/test_definite.sage::test_positive_cone_character_and_real_spinor_norm_are_independent_computations
just -f ~/ai-review-ci/justfiles/sage.just -d . sage-pytest-focus tests/lattices/test_definite.sage::test_the_component_character_is_multiplicative_and_cuts_out_the_cone_subgroup`; unchanged two selected test cases; direct original-clause comparison; fresh ordinary allocator re-evaluation; final independent delivery review and tested=published SHA.

**Target Platform**: Existing Linux/Sage/OpenMath environment.

**Project Type**: Mathematical library with native planning and issue delivery.

**Performance Goals**: Not stated by the request.

**Constraints**: Preserve exact Lorentzian guard and tests; keep type-IV spinor/discriminant work at #286; one combined T001 with original acceptance fully evidenced at landing; no later durable-file edit.

**Scale/Scope**: #288 only; #286 and unrelated operations excluded.

## Constitution Check

*GATE: Must pass before research and after design.*

- **Authority/order**: #288 and this feature own the work; planning precedes ordinary next-open/no-open re-evaluation, the closed #288 Authority/terminal evidence is checked separately, and exact T001 has no prerequisite. PASS.
- **Mathematical boundaries**: Preserve U behavior, Lorentzian signature `(1,n)` guard and GHS real-spinor-norm Coble route. No conflation or alternate implementation. PASS.
- **Tests/evidence**: Both original test names and assertions remain unchanged and must pass on final main. No box is ticked before evidence exists. PASS.
- **Native execution**: One exact T001 binds once to its own ready scope. There is no T002 or scope rebind, and independent acceptance/publication/closure state verification remains post-commit native gates, not future checklist rows. PASS.
- **Independence/delivery**: Design/specification accepted; plan/task/contribution reviews occur at native stages. Native delivery requires final regression and tested=published SHA, then verifies the already completed closure without repeating it. PASS.
- **Attribution/simplicity**: Only this feature and later named result are attributable; no scheduler, dashboard, service, runtime target or new support machinery. PASS.

Post-design check: data model, contract and quickstart preserve the same providers and lifecycle. PASS.

## Project Structure

```text
specs/589-positive-cone-character/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/positive-cone-character.md
├── checklists/requirements.md
└── tasks.md
results/issue288-acceptance.md
src/sage_extensions/categories/lattices.py             # existing owner, unchanged
src/sage_extensions/categories/lattice_morphisms.py     # existing predicate, unchanged
tests/lattices/test_definite.sage                      # unchanged acceptance
```

**Structure Decision**: Reuse existing public owners and tests. Planning changes only this feature. T001 consumes the completed issue-body checklist/readback and adds only the durable acceptance record through its single native scope.

## Execution order and commit boundaries

1. **Planning publication (plan_only).** Land this spec, plan, research, data model, contract, quickstart and quality checklist, followed by the independently reviewed itree-v1 tasks.md. Independent planning acceptance names its actual reviewed revision. This supplies missing Allocator input, not implementation or closure.
2. **Ordinary re-evaluation and closed-issue reconciliation.** The unmodified allocator computes readiness for the actual issue returned by `itree next`, or reports no open work. Retain that fresh output together with the unique #288 Authority query and the recorded closed-completed state. Closed #288 cannot be returned as the next open issue, so no #288-specific readiness verdict is fabricated. The sealed commission remains pending for explicit scoped T001 admission; after delivery its native gate decides whether the actual ordinary result and terminal evidence satisfy the original operation, and records counterevidence rather than `verified` if its literal #288-specific expected output remains unavailable.
3. **Explicit exact T001 start and one bind.** With the #288 commission still pending, start positional `dzackgarza/sage-extensions#288`, `feature=specs/589-positive-cone-character`, `tasks=T001`, with the completed source-authority issue edit/readback. That exact unit binds once before editing; no second credential or issue mutation is requested. No domain is fabricated and no ordinary research-task allocation is forced.
4. **T001 landing.** Consume the existing issue-body checklist and its actual source-authority readback. Write `results/issue288-acceptance.md` as its durable copy with every original consumer/acceptance/checklist clause and the type-IV correction. The completed issue edit/readback, existing repair and original tests make every included original item genuinely complete at landing, so no new issue mutation or credential is required. Independent contribution review/publication/closure are native gates only, never impossible future checklist items. The two unchanged U regressions are the focused landing check.
5. **Native converge/audit/deliver.** Final regression/evidence is checked on published SHA and independent contribution review accepts. Native delivery verifies the already complete original checklist and the already completed closure state; no second close or later durable-file edit occurs and #286 is not certified.
6. **Commission verification.** Only after actual delivery, write the commission's delivery record with identical tested/published SHA and original-operation locators. Compare the retained actual ordinary output with the sealed #288-specific expectation. If closure makes that exact output impossible and no owner-amended acceptance exists, use the native counterevidence route with the ordinary-output and closed-state locators; never silently redefine the expectation or claim verified delivery of evidence that does not exist.

**Providers and consumers**: `67c96ef3eb`, its tests and source owners are ancestors of the planning baseline; no new mathematical provider is missing. GHS/Oguiso-Yu type-IV conventions and #357 checklist precedent already exist. The completed original issue checklist/readback and closed state are providers to T001 and native verification, not consumers of a new T001 issue write. Only the durable result consumes T001's new artifact; fresh ordinary allocation consumes planning publication; commission verification consumes the actual ordinary result, #288 terminal evidence and later tested=published evidence. No cross-feature cycle or component retirement exists.
