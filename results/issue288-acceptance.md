# #288: acceptance, item by item

The positive-cone repair landed at `67c96ef3ebd942d06262f7f63da50ff7ecf6696d`; the two original tests passed on published `0a33464a50f40c2bf98571c2c3a8dce57c207a23`. The independently reviewed planning record is published at `f7f8a574a51de4741072641da5702c4eb245df4f`. This is the durable copy of the completed source-authority checklist. It preserves every original acceptance clause and the corrected type-IV boundary; no new mathematical computation or issue mutation is claimed.

## 1. Public Lorentzian operation and signature guard

**Completed clause.** `L.component_character()` on an admitted indefinite lattice of signature $(1,n)$, $n\ge 1$, returns the character $O(L)\to\{\pm1\}$ whose kernel is the positive-cone-preserving subgroup $O^+(L)$ (the Lorentzian positive-cone component character), and `g.preserves_positive_cone()` on an isometry returns a Boolean. The shared signature guard remains the existing Lorentzian $(1,n)$, $n\ge 1$ condition (`has_two_component_positive_cone()`), not generalized to other indefinite signatures.

**Route and evidence.** Fix `67c96ef3eb` centralizes finite-signature-count handling in `Lattices.has_two_component_positive_cone()` and uses it in `component_character`, `positive_cone_subgroup`, `preserves_positive_cone`, and `hyperbolic_geometry.PositiveConeComponents`. It checks both cardinal entries with `is_finite()` before integer conversion and retains explicit Lorentzian refusals. In `U`, reflection in `e+f` exchanges cone components and reflection in `e-f` preserves them: the Boolean values are `False` and `True`; the component character is multiplicative and differs from determinant, whose value on their product $-\mathrm{id}$ is 1. Independent GHS real-spinor-norm values are −1 and +1. The original tests assert these mathematical facts, not merely successful return.

## 2. Original independent-computation test

**Completed clause.** `tests/lattices/test_definite.sage::test_positive_cone_character_and_real_spinor_norm_are_independent_computations` passes on main with its assertions unchanged.

**Evidence.** On landing commit `0a33464a50f40c2bf98571c2c3a8dce57c207a23`, the issue's source-authority pytest run returned `2 passed, 24 deselected in 3.95s`; its assertions are byte-identical through `f7f8a574`. At this durable unit's landing revision, the exact selector was invoked and reached pytest only after setting `SAGE_PYTHON_BIN`; `qc_sage_rewrite` then failed before collection with `TypeError: a bytes-like object is required, not 'tuple'` (`.scratch/9e8eb599/landing-selector-1-sage.log`). Executing this test's unchanged ten public assertions directly under Sage at `f7f8a574` passed (`.scratch/9e8eb599/landing-direct-original.log`). The preparser error is not reported as a product failure or as a pytest pass.

## 3. Original character/kernel test

**Completed clause.** `tests/lattices/test_definite.sage::test_the_component_character_is_multiplicative_and_cuts_out_the_cone_subgroup` passes on main with its assertions unchanged.

**Evidence.** The same published-main run at `0a33464a` returned `2 passed, 24 deselected in 3.95s`, and this test's assertions are byte-identical through `f7f8a574`. Its exact selector encountered the same pytest collection-only tuple/bytes failure (`.scratch/9e8eb599/landing-selector-2-sage.log`). Its unchanged eight public assertions also passed directly at `f7f8a574` in `.scratch/9e8eb599/landing-direct-original.log`, which records all 18 assertions from both original tests and `DIRECT_ORIGINAL_ASSERTIONS_OK`.

## 4. Corrected type-IV/Coble boundary

**Completed clause.** The erroneous Coble/$T_{Co}$ dependency is corrected in the issue contract: $T_{Co}$ has signature $(2,9)$, so the Lorentzian positive-cone component character does not cut out its type-IV positive group. The #286-corrected group contract uses `O_plus`/real spinor norm as appropriate. No Lorentzian guard was weakened and no $T_{Co}$ orbit/group computation was claimed by this issue.

**Route and evidence.** The corrected issue contract cites the specification analysis and #286 comment <https://github.com/dzackgarza/sage-extensions/issues/286#issuecomment-7620872420>. In signature $(1,n)$ the positive-vector locus deformation-retracts to $S^0$ and has two components; in signature $(2,9)$ it retracts to $S^1$ and is connected, so it admits no nontrivial component-permutation character. Gritsenko–Hulek–Sankaran, arXiv:0810.1614 §1 eq. (2), supplies the real-spinor normalization with reflection factor $-(v,v)/2$. A norm-2 reflection is integral, fixes the discriminant class, and has real-spinor sign −1 despite the connected positive-vector locus. Actual Coble subgroup/discriminant/orbit acceptance remains with #286.

## 5. Acceptance and closure checklist restoration

**Reopening clause.** The issue had no acceptance or closure checklist. The complete original objective and acceptance had to be restored without narrowing or premature checking; checkboxes and commit history alone were not correctness evidence.

**Evidence.** All four source-authority acceptance items above are checked with source and test evidence. Comment <https://github.com/dzackgarza/sage-extensions/issues/288#issuecomment-7860987680> identifies the issue edit/readback prerequisite. Its satisfaction is established by the final issue body/readback and closure fields, not by that earlier request comment. The issue's final readback reports it closed completed at `2026-12-19T04:44:04Z`. This file is its durable copy, preserving the original public operation, both named unchanged tests, guard repair, and corrected type-IV boundary. No second issue mutation or second close was performed, and no unfinished independent-review, publication, or ordinary-allocation item is checked here.
