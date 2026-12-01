# Issue 636: direct proper-image plane fibre

Base: `e5c08b8236fa017af6b210d935f7d9b5f6e36d6c`. Red proof: `2ce853c`.
The pre-fix public character-order call enters full ambient integral generation;
`issue636-positive-character-image-red.log` is a liveness record, not acceptance.

## Repair

Retain the two exact source packages under `sage_extensions/certificates` with
their SHA-256 digests. At the Coble owner, construct the standard-basis integral
reflections, the eight base planes and the 28 plane-stabilizer isometries.
Check Gram preservation, primitive isotropic bases and plane stabilization.
Independently compute, from the 527 singular classes in the standard basis:
`Q` from the ten finite reflection images, `S` from the 28 matrices and `F`
from the 15 supplied finite generators. Check eight distinct right `S`-cosets
and 23715 distinct finite-plane words. These facts, not the package's stated
counts, establish the complete `Q/S` section by Dutour Sikirić--Hulek, Lemma
3.6. `S` remains a proper subgroup of `F`.

Use those direct lifts in the existing finite-character quotient. Add one
section-driven input to the existing plane transport iterator, retaining word
spellings instead of materializing every integral lift. The unique existing
ambient plane orbit is realized at the source base plane; the direct section
supplies every right-coset representative and its 28-generator stabilizer.

Leave the public cusp and incidence ownership in place. The existing incidence
constructor checks every line/plane flag, both endpoint transporters and exact
membership in `Otilde+`. Its lifted double-coset flags and spinor correction
are the independently checked integral equivalent required here; no finite
only or transporter-free incidence is substituted.

## Acceptance

1. The red character-order test passes unchanged.
2. Bounded exact tests check the source hashes and all finite section assertions
   above, all 28 Gram/stabilizer identities, eight primitive seed bases and
   representative exact spinor-positive transporters.
3. The public `Otilde+(T_Co).cusps(2)` row yields 189720 primitive planes over
   23715 finite classes, eight per class. It is streamed with the existing
   lift-release ownership.
4. The public `tits_building_incidence()` row yields 569160 distinct records.
   Every record has a primitive integral line contained in its plane and both
   transporters in `Otilde+`; every constructor performs these checks. The
   full-row driver checks all records and releases materialized flags.
5. Run the complete rows as the planned CI acceptance, without a cap as a
   mathematical verdict. Report actual time, memory and the pinned image.
   Other `Otilde` and `R/Gamma` rows stay outside this issue in #381.
6. Delivery is not mathematically complete until an independent reviewer reads
   the construction. The implementation owner does not author that review.
