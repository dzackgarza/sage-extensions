# Data model: positive-cone character allocation completion

## Lorentzian component character

- **Lattice**: `U`, signature `(1,1)`, with basis `(e,f)`, `q(e,e)=q(f,f)=0`, `q(e,f)=1`.
- **Exchange**: reflection in `e+f`; `preserves_positive_cone()` is False, character value is nontrivial, GHS factor is −1.
- **Preserve**: reflection in `e-f`; preservation is True, character value is identity, GHS factor is 1.
- **Product**: exchange × preserve = −id; determinant is 1 but component character is nontrivial, proving the character is not determinant alone.
- **Guard**: outside `(1,n)` the existing guard refuses; finite signature values become integers after `is_finite()`.

## Type-IV distinction

In signature (2,9) the positive-norm vector locus is connected, so only a trivial component-permutation action exists. It cannot provide a nontrivial Coble group character. Use GHS real-spinor norm and #286's actual discriminant/orbit route.

## Authority feature

`specs/589-positive-cone-character/spec.md` uniquely links #288. Its lifecycle is draft planning, independently accepted revision, ordinary next-open/no-open allocation re-evaluation with separate closed-#288 evidence, exact T001 execution and native verified delivery. Planning visibility is not closure. The sealed #288-specific ordinary-output expectation is reconciled only at the native commission gate, never by fabricating a closed-issue result.

## Acceptance checklist

The completed issue body and `results/issue288-acceptance.md` contain every original consumer/acceptance/checklist clause and type-IV correction. Each original item is checked by existing mathematical evidence and the completed source-authority write/readback. No second issue mutation or second close is needed. Independent review, publication and verification of the existing closure are native workflow gates and are not rows in this file.
