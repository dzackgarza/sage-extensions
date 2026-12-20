# #293: acceptance, item by item

The restricted-scalars repair landed at `e20082afd07c95f9617f4a91adf239c297bfad60`. The independently reviewed Authority-linked planning record is published at `e94fbce6b88c05be837e744e3135616ad5d1a745`. This is the durable copy of #293's completed source-authority acceptance checklist. It preserves the original ring-built input, the disjunctive acceptance, the delivered public behavior and the checklist-restoration requirement. It claims no new product implementation, lattice-database card certification, or second issue mutation or closure.

## 1. Original restricted-ring call and permitted outcome

**Completed clause.** For the $A_2$ Gram tensor and the original restricted-scalars view of the ring $\mathbb Q$,

```python
V = Modules(QQ).restriction_of_scalars(ZZ.fraction_field_map())(QQ)
L = Lattices(ZZ)([[2, -1], [-1, 2]])
form = FormModules(ZZ)(
    ZZ.free_module(2).bilinear_hom_space(V)(L.gram_tensor())
)
form.is_base_ring_valued()
```

the call must either raise a `TypeError` naming the expected module or answer `True`. This alternative applies to the original ring-built `V`; it is not a universal rejection guarantee for arbitrary non-module inputs. The historical answer `False` is not accepted, and `QQ.regular_module()` is not substituted for `V`.

**Route and evidence.** Commit `e20082afd07c95f9617f4a91adf239c297bfad60`, `fix: a form over a restricted ring reads that ring's regular module (#293)`, is present in main history. Its public implementation retains the restricted-scalars view and reads the ring through the field's rank-one regular module when evaluating form values. The completed issue readback records the same original construction answering `True`, thereby satisfying the permitted alternative without narrowing it to `TypeError`.

## 2. Regular-module comparison and numerical behavior

**Completed clause.** The form constructed from the original ring and the form constructed from `QQ.regular_module()` both answer `True`, and their public pairings agree. The historical `_as_numerical_tensor()` coordinate-domain `ValueError` no longer occurs.

**Evidence.** The authoritative issue readback records:

```text
V in Modules(ZZ)? True
is_base_ring_valued: True
regular_module is_base_ring_valued: True
gens len 2 2
form.form()(g0,g0): 2*[0]
form2.form()(g0,g0): 2*[0]
form.form()(g0,g1): -[0]
form2.form()(g0,g1): -[0]
tensor[0,0]: 2
OK
```

Thus the ring-built and explicit regular-module forms have equal public pairings on the checked generators, the $A_2$ values are integral, and the former numerical failure is absent. The regular-module construction is a semantic comparison, not a replacement input.

## 3. Existing public regression and scope boundary

**Completed clause.** The original public call and its regular-module comparison have a repository regression, with no change to the issue's mathematical boundary. Lattice-database card values and the separate rational-Gram caller defect #304 are not certified by this record.

**Evidence.** `tests/modules/test_scalar_change_between_z_and_q.sage::test_a_form_over_a_restricted_ring_reads_the_ring_s_regular_module`, introduced by `e20082af`, constructs `view = restriction(QQ)`, checks that its extension is `QQ`, asserts `is_base_ring_valued() is True` for both the ring-built and regular-module forms, and compares their public first-basis-vector pairings. Owner review comment <https://github.com/dzackgarza/sage-extensions/issues/293#issuecomment-6707608431> identifies the pre-repair wrong answer, the merged public regression and this exact scope boundary. This durable unit changes neither that implementation nor that test.

## 4. Acceptance and closure checklist restoration

**Reopening clause.** The issue had no acceptance or closure checklist. Its original objective and every acceptance criterion had to be restored without narrowing or premature checking; checkboxes and commit history alone were not correctness evidence.

**Evidence.** The final #293 body contains `## Acceptance checklist` with the original `TypeError`-or-`True` clause checked and with the repair commit, public regression, `True` result, equal pairings and numerical evidence above. The issue readback reports it closed completed at `2026-12-18T23:45:14Z`. The completion is established by that final body/readback and the actual public evidence, not by the existence of a checkbox or commit alone. This file is its durable repository copy. No second issue-body mutation or second close was performed, and no unfinished independent-review, publication or ordinary-allocation obligation is checked here.
