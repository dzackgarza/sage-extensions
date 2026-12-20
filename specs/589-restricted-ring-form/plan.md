# Implementation Plan: Restricted-ring form allocation completion

**Branch**: `589-restricted-ring-form` | **Date**: 2026-12-18 | **Spec**: [spec.md](spec.md)

## Summary

Retain delivered public restricted-scalars behavior and the completed source-authority checklist. Publish an independently reviewed Authority-linked #293 feature, then run the unchanged allocator and retain its actual next-open/no-open/not-ready output without substituting closed #293. Starting one exact owner-sdd T001 under the still-pending #293 commission reuses that completed checklist/readback and publishes only `results/issue293-acceptance.md`. Any older sealed #293-specific output expectation follows native counterevidence; no second editor, issue mutation, close, implementation or custom scheduler is authorized.

## Technical Context

**Language/Version**: Existing Sage 11.0.rc0 `.sage`/Python library and tests.

**Primary Dependencies**: Existing restricted-scalars and form public operations; `tests/modules/test_scalar_change_between_z_and_q.sage`; #293 and `results/issue293-acceptance.md`; shared Spec Kit/OpenMath ordinary cycle.

**Storage**: Existing issue body/readback, durable result and this feature's planning files. No parallel tracker or new authentication service.

**Testing**: Existing exact selector `just -f ~/ai-review-ci/justfiles/sage.just -d . sage-pytest-focus tests/modules/test_scalar_change_between_z_and_q.sage::test_a_form_over_a_restricted_ring_reads_the_ring_s_regular_module`; comparison against original checklist; actual ordinary allocator re-evaluation; final independent delivery review and identical tested/published SHA. If the preparser wrapper cannot collect, directly execute the unchanged original public test bodies rather than claiming a pytest pass.

**Target Platform**: Existing Linux/Sage/OpenMath environment.

**Project Type**: Mathematical library with native planning and durable acceptance delivery.

**Performance Goals**: Not stated by the request.

**Constraints**: Preserve exact original `V`, disjunctive acceptance, public implementation and existing open-only allocator. One combined exact T001 reuses the completed checklist, has no second issue mutation, and closes no issue a second time. No later durable-file edit, rebind or new domain is introduced.

**Scale/Scope**: #293 only; cards and #304 excluded.

## Constitution Check

*GATE: Must pass before research and after design.*

- **Authority/order**: #293 and this feature own planning and durable acceptance. Planning precedes honest ordinary output; exact T001 has no intra-feature prerequisite. Stale closed-#293 output expectations use native counterevidence rather than a new provider. PASS.
- **Mathematical boundary**: Original `V`, public bilinear-hom/form operations and regular-module semantic comparison remain exact. No alternate implementation or result is added. PASS.
- **Tests/evidence**: Existing public regression and equal public pairings are required at final publication. No test or expectation is weakened and no clause is ticked without evidence. PASS.
- **Native execution**: One combined unit binds once with no T002, early prerequisite or exact-run scope change. No future process checkbox is needed. PASS.
- **Independence/delivery**: Independent design/specification/plan/task/contribution reviews occur in native order. Final tested=published evidence and existing-closure verification follow publication; no second close occurs. PASS.
- **Attribution/simplicity**: Only this feature and later durable result are attributable. No scheduler, editor service, dashboard, performance target or support machinery is introduced. PASS.

Post-design check: data model, research, contract and quickstart keep the same boundaries and completed providers. PASS.

## Project Structure

```text
specs/589-restricted-ring-form/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/restricted-ring-form.md
├── checklists/requirements.md
└── tasks.md
results/issue293-acceptance.md
src/sage_extensions/categories/modules/pure/modules.py  # existing owner, unchanged
tests/modules/test_scalar_change_between_z_and_q.sage   # existing regression, unchanged
```

**Structure Decision**: Reuse the existing public owner and regression. Planning changes only this feature; exact T001 adds only the durable record and consumes the already completed issue checklist/readback.

## Execution order and commit boundaries

1. **Planning publication (plan_only).** Land this spec, plan, research, data model, contract, quickstart and requirements checklist, followed by independently reviewed itree-v1 tasks.md. Independent planning acceptance names the actual published revision. This supplies the previously absent feature/planning input; it neither implements mathematics nor closes anything.
2. **Ordinary re-evaluation.** After publication, the unmodified allocator computes its actual next-open readiness, honest not-ready state, or no-open result. Closed #293 cannot be returned by `itree next`, so this output is never called a #293 decision. Record unique #293 Authority and terminal evidence separately. If sealed `349107b2` still literally requires ordinary output for #293, later native verification must record counterevidence rather than substituting another issue, silently narrowing acceptance or inventing ready state. The commission stays pending for exact scoped admission while that output is compared.
3. **Explicit exact T001 admission.** With `349107b2` pending, start positional `dzackgarza/sage-extensions#293`, `feature=specs/589-restricted-ring-form`, `tasks=T001`, from the reviewed committed task graph and an in-scope clean checkout. No holder label supplies fictitious authentication; no domain, scheduler or issue editor is created. Exact T001 binds once.
4. **T001 landing.** Consume the completed source-authority checklist/readback and write `results/issue293-acceptance.md` with the original `V`, disjunctive acceptance, delivered True comparison, absent numerical error and reopening/checklist clause. Those genuinely complete original clauses are evidenced by `e20082a`, the public regression and actual readback. Only the durable artifact is new; no second editor, issue mutation or close occurs. Run the exact focused regression once at the execution commit/push boundary and record tested SHA/log, retaining direct original public-body fallback when the preparser fails collection.
5. **Native converge/audit/deliver and commission reconciliation.** Independent contribution acceptance applies to the published unit. After publication verify tested SHA matches published SHA and reuse the execution regression log unless code/test/config/dependency changes invalidate it. Native delivery verifies the already complete issue checklist and closed-completed state without a second close or durable-file edit. Only after actual delivery does `349107b2` compare actual ordinary evidence against its sealed expectation; if #293-specific output cannot exist because of closure, record counterevidence with its ordinary-output/terminal locators rather than `verified`, while the completed delivery remains honest.

**Providers and consumers**: `e20082afd07c95f9617f4a91adf239c297bfad60`, the public regression and completed source-authority issue checklist predate planning/T001; no mathematical provider or new editor is needed. The durable result is the only T001-produced consumer. Ordinary allocation consumes planning publication and uses open-only semantics. Native delivery consumes the reviewed unit and existing terminal state. Commission verification consumes tested=published delivery plus terminal/counterevidence. No cross-feature cycle or component retirement exists.
