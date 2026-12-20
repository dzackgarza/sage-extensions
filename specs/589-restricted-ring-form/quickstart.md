# Quickstart validation: restricted-ring form allocation completion

## 1. Public regression

At the T001 execution commit/push boundary run:

```sh
just -f ~/ai-review-ci/justfiles/sage.just -d . sage-pytest-focus tests/modules/test_scalar_change_between_z_and_q.sage::test_a_form_over_a_restricted_ring_reads_the_ring_s_regular_module
```

Expected: existing public test passes with True on original and regular-module views and equal public pairing. Implementation and test are unchanged by planning. If the preparser wrapper cannot collect, retain the raw `qc_sage_rewrite` diagnostic and invoke the same original public body directly; do not report wrapper setup as a passing test.

## 2. Authority and allocator

At accepted planning revision, inspect all head `spec.md` Authority lines. Exactly this feature links #293. The next unmodified ordinary cycle returns its actual next-open task, honest not-ready state or no-open result. Because #293 is closed completed, `itree next` cannot select it, so do not call that output a #293 decision. Keep distinct closed issue body/evidence. While `349107b2` is pending, scoped T001 uses positional #293, feature `specs/589-restricted-ring-form` and task `T001`, without inventing a domain, editor or second issue mutation. After actual delivery its sealed #293-specific output expectation is counterevidenced if closure still makes that exact output impossible.

## 3. Durable checklist and delivery

At T001 landing, compare the completed source-authority issue write/readback with durable `results/issue293-acceptance.md` and original objective/reopening. Preserve original `V`, both allowed outcomes, delivered True comparison, no hidden errors and checklist clause. Only existing mathematical/checklist clauses are ticked at landing, each citing actual evidence; independent review/publication/existing-closure verification stay native gates, not future rows. Run exact public regression at commit/push. Native converge/audit/deliver verifies final evidence on the published SHA and already closed-completed checklist without a later file edit or second close.
