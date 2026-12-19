# Phase 0 research: discriminant sequence allocation completion

## Decision: preserve the delivered mathematical owner

**Rationale**: At starting main `66d5f61947f8c7413c265941d601bb63058a535f`, `src/sage_extensions/categories/lattice_orbit_invariants.py:296-372` computes `orthogonal_cardinality = lattice.orthogonal_group().cardinality()`, uses integer division only when `orthogonal_cardinality.is_finite()`, and otherwise returns the cardinal itself. The unchanged public tests in `tests/lattices/test_the_discriminant_sequence_of_an_indefinite_lattice.sage` cover trivial discriminant data and infinite kernel on `U + U`, the integer `2` on `<2>`, and the finite-indefinite integer `4` on `U`. The historical pre-repair conversion at `bed77fdde5adf2d7e89a369900f0797130db1938` is documented in `c0aaeab9`. Repeating the repair would add risk without meeting a new requirement.

**Alternatives considered**: Reimplementing the finite/infinite branch, rejecting indefinite input, adding an option/sentinel/string, and caller-side recovery were rejected because they alter or hide correct mathematical behavior.

Sources: issue #309 and its verification comments; `results/issue309-acceptance.md`; commits `3a7c64517e99f6825dc85cbecef6b727db1b9246`, `d462427f025ebae6adb0e4ef93706639c993f035`, `c0aaeab9595ad334f206a0b584e04bfd4a91aeee`.

## Decision: use the existing Authority-linked planning and allocation route

**Rationale**: The starting head `specs/*/spec.md` files are `000-feedback-loop`, `001-cas-native-prerequisites`, `277-coloured-vector-transporter`, `588-compact-cusp-rows` and `589-positive-cone-character`; none carries an Authority line for #309, matching refusal `584d95cb` (`[]`). The runbook requires such a link before it evaluates task, readiness, approved-plan revision and other fields. `specs/588-compact-cusp-rows` and the #288 remediation `specs/589-positive-cone-character` (published `f7f8a574`, T001 executed in `d2e2e9d0`) are the actual precedents. The next ordinary cycle must compute its own result, including an honest no-open or another genuine unmet field.

**Alternatives considered**: An Authority-only shortcut, custom allocation, hand-signed ready result, replacement queue, or a new scheduler were rejected because they bypass missing plan/review evidence and create another scheduling authority.

Sources: owner refusal `584d95cb`; runbook *Binding an assignment*; `specs/588-compact-cusp-rows/spec.md`; `specs/589-positive-cone-character/{spec.md,plan.md,tasks.md}` at `66d5f619`; installed allocator `~/ai/scripts/speckit-flow` at `9995b027` (unowned-issue `issue_action`).

## Decision: reuse the delivered acceptance and closure evidence

**Rationale**: Issue #309 is closed completed (2026-12-18T20:10:40Z) with a four-item checked acceptance checklist, and `results/issue309-acceptance.md` was published in `514f1732c912da91fee201fc3eb2b9c45705779d`. Owner-sdd `182f7115` delivered that evidence; investigations `361a6dd4` and `52b5a61d` completed; the predecessor's checklist-delivery T001/T002 provider cycle (PL-001) is no longer outstanding. This feature consumes the existing evidence and requests no second issue mutation or close. Because all acceptance work is already delivered, no post-planning execution unit or new durable record is required; the task document records the delivered evidence as one already-complete task and creates no open obligation.

**Alternatives considered**: Repeating the acceptance delivery or reopening/closing #309 again would duplicate already published evidence and risk an unauthorized mutation; adding an open post-planning task would require a new commission and invent an obligation that the delivered evidence already satisfies.

Sources: issue #309 details/checklist; `results/issue309-acceptance.md` at `514f1732`; runs `182f7115`, `361a6dd4`, `52b5a61d`; #357 `results/issue357-acceptance.md`; #288 `specs/589-positive-cone-character/tasks.md`.

## Independent mathematical convention

Sage's official `FinitelyPresentedGroup.cardinality()` documents integer-or-Infinity results and finite `6` versus infinite `+Infinity`; its combinatorics tutorial explains that Python `len()` cannot express infinite cardinality. This independently supports returning the lattice's actual infinite cardinal through the existing public record rather than coercing it to integer.

No unresolved clarification remains. No performance, timeout, retry, scale or hardening research was created because the request states none.
