# Data model: discriminant sequence allocation completion

## Discriminant-action record

The existing dictionary returned by `L.discriminant_sequence_data()` is unchanged. Its relevant fields and validation are:

| Field | Required value/meaning |
| --- | --- |
| `discriminant_factors` | `[]` for `U + U`; `[2]` for `<2>` |
| `discriminant_group_order` | `1` for `U + U` |
| `image_order` | `1` for the required controls |
| `kernel_order` | Actual kernel cardinal: infinite for `U + U`, integer `2` for `<2>`, integer `4` for `U` |
| `mm_trivial` | `True` for `U + U` |
| `image_normal` | `True` for `U + U` |

For finite orthogonal groups, `kernel_order * image_order == |O(L)|` and integer conversion is valid. For infinite orthogonal groups, the finite discriminant image forces an infinite kernel, and `kernel_order` preserves that cardinal. Finiteness, not indefiniteness, selects the representation.

## Authority-linked feature

`specs/590-discriminant-sequence/spec.md` uniquely links #309 through its `Authority:` line. Its lifecycle is draft, independently accepted planning revision, then ordinary allocator evaluation. Publication is not an allocation signature and does not close #309.

## Delivered acceptance record

Issue #309's checked checklist and its durable copy `results/issue309-acceptance.md` carry the original requirements and deciding evidence. They are already published at the starting revision and are consumed unchanged; no second issue mutation or close is requested.

## Planning record

The unique Authority-linked feature `specs/590-discriminant-sequence` and its planning documents supply the missing allocation input. No post-planning durable record is planned: the refusal `584d95cb` is preserved in the planning record and intake evidence, and the acceptance evidence is already published in `results/issue309-acceptance.md`. The task document carries that delivered evidence as one already-complete task and creates no open obligation.
