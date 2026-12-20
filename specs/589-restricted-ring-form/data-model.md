# Data model: restricted-ring form allocation completion

## Restricted-ring form

- **Input view**: `V = Modules(QQ).restriction_of_scalars(ZZ.fraction_field_map())(QQ)`, with A2's integral Gram tensor.
- **Public answer**: For original ring-built `V`, either True or a TypeError naming the expected module is permitted; delivered implementation chooses True. No universal contract for arbitrary non-module inputs is added. False on integral A2 is a defect.
- **Comparison**: Explicit regular-module form also returns True and gives same first-basis-vector public pairing.
- **Identity**: Regular module is a semantic comparison, not a replacement for original `V`.

## Authority-linked feature

`specs/589-restricted-ring-form/spec.md` is the unique #293 Authority feature. Lifecycle: draft planning, independently accepted revision, ordinary next-open/no-open re-evaluation with distinct closed-#293 evidence, exact T001 and native verified delivery. Planning visibility is neither allocation nor closure, and actual next-open output cannot substitute for #293 after closure.

## Acceptance checklist

The completed issue body and durable `results/issue293-acceptance.md` contain the original invocation, allowed outcomes, True comparison, red/green history and checklist clause. Each original item is supported by existing repair, public test, commit and completed source-authority write/readback. No unchecked future process obligation is added. Native independent review, tested=published publication and existing-closure verification are workflow gates, not future checklist items. No second mutation/close, domain or synthetic allocator result is introduced.
