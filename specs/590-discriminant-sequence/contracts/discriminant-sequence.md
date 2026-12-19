# Contract: discriminant sequence and allocation re-evaluation

## Public mathematical call

Call `L.discriminant_sequence_data()` with no added options or modes.

- `L = U + U`: return the existing record with `discriminant_factors == []`, `discriminant_group_order == 1`, `image_order == 1`, `mm_trivial is True`, `image_normal is True`, and `kernel_order == L.orthogonal_group().cardinality()`, whose `is_finite()` is false.
- `L = <2>`: preserve `discriminant_factors == [2]` and `image_order == 1`, and return integer `kernel_order == 2`.
- `L = U`: return integer `kernel_order == 4` although `L` is indefinite.
- Before the repair (`bed77fdde5adf2d7e89a369900f0797130db1938`), the public infinite case raises `TypeError: cannot convert infinite cardinal ℵ_0 to integer`. At accepted repaired revisions, the unchanged public regression passes.

No alternative method, schema, sentinel, recovery action or branch on indefiniteness is part of this contract.

## Allocator call

The ordinary cycle uses its existing call `speckit-flow allocate --lanes SNAPSHOT OWNER/REPO --holder CHAT`. Before this feature, #309's Authority lookup returns `[]`. After accepted publication, the same lookup returns this one feature. The next ordinary cycle then evaluates all other readiness fields itself; an honest next-open, no-open or not-ready diagnostic is the expected result when another source is unmet. This feature supplies no allocation token, scheduler or hand-approved ready result, and closed #309 is not represented as a fresh open assignment.

## Delivered acceptance record

Issue #309's checked checklist and `results/issue309-acceptance.md` are already published and retained unchanged. No post-planning execution unit or new durable record is part of the contract: the refusal is preserved in the planning record, the four unchanged public tests are cited from the delivered acceptance evidence (any actual rerun uses the focused `just test-file` recipe and is not claimed here), and no second issue mutation, credential, close or source/test change is requested.
