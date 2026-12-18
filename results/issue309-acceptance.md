# #309: the acceptance, item by item

The mathematical work is already published: c0aaeab9595ad334f206a0b584e04bfd4a91aeee adds
the regression, 3a7c64517e99f6825dc85cbecef6b727db1b9246 repairs the cardinality handling at
`src/sage_extensions/categories/lattice_orbit_invariants.py`, and
d462427f025ebae6adb0e4ef93706639c993f035 corrects the finite-indefinite case. The issue was
reopened because the authoritative body had no acceptance or closure checklist. This note
restores every clause of the original body without narrowing any of them and names the
commit, test and run that decide each one; no computation here is new.

## 1. Regression through the public call on $U\oplus U$, with the reported failure demonstrated

**Original clause.** *Add a regression through this public call on $U\oplus U$, demonstrate the
reported failure.*

**Route.** `tests/lattices/test_the_discriminant_sequence_of_an_indefinite_lattice.sage`
constructs `Lattices(ZZ)("U") + Lattices(ZZ)("U")` and calls
`lattice.discriminant_sequence_data()` — the exact public entrypoint named in the issue. The
first two tests assert the trivial discriminant group and the infinite kernel at that
boundary.

**Evidence.** c0aaeab9 records the pre-repair run against `bed77fd` in an isolated checkout
with the held port `991b88b0` bound: `2 failed, 1 passed in 6.06 s`, both failures the reported
`TypeError: cannot convert infinite cardinal ℵ_0 to integer` from
`lattice_orbit_invariants.py:345`, where
`int(lattice.orthogonal_group().cardinality())` converted the infinite order. The finite
$\langle 2\rangle$ case passed there, so the failure was specific to the infinite kernel.

## 2. The public call returns discriminant-action data with mathematically correct group and kernel cardinalities on $U\oplus U$

**Original clause.** *Calling `discriminant_sequence_data()` on the indefinite lattice
$U\oplus U$ must return its discriminant-action data with mathematically correct group and
kernel cardinalities.*

**Route.** `U\oplus U` is unimodular, so `discriminant_factors` is empty,
`discriminant_group_order` and `image_order` are 1, `mm_trivial` and `image_normal` hold. The
image lies in $O(A_L)$, which is finite because $A_L$ is; hence
$|O(L)|=|\ker|\cdot|\mathrm{image}|$ and $|\ker|=|O(L)|=\aleph_0$ when $O(L)$ is infinite — a
cardinal, not an integer.

**Evidence.** The repair is in 3a7c6451 and d462427f0 at the mathematical owner
(`src/sage_extensions/categories/lattice_orbit_invariants.py`). Re-run on this commit:
`just test tests/lattices/test_the_discriminant_sequence_of_an_indefinite_lattice.sage` gave
`4 passed in 6.37s`, including `test_the_unimodular_indefinite_plane_has_trivial_discriminant_data`
and `test_the_kernel_of_the_discriminant_representation_is_infinite`, which assert
`kernel == lattice.orthogonal_group().cardinality()` and `kernel.is_finite() is False`.

## 3. Cardinality handling is repaired at its mathematical owner, with indefinite inputs kept and no hidden error

**Original clause.** *Repair cardinality handling at its mathematical owner. Preserve the
finite discriminant-group data and represent the kernel's actual cardinality; do not remove
indefinite inputs or hide the error.*

**Route and evidence.** The owner now computes
`orthogonal_cardinality = lattice.orthogonal_group().cardinality()` and forms
`kernel_order = int(orthogonal_cardinality) // image_order` only when
`orthogonal_cardinality.is_finite()`; otherwise it returns the cardinal itself. The public
call still accepts indefinite lattices and still raises on the underlying engine errors it
does not own; the conversion `int(infinite cardinal)` was deleted, not caught. The
nontrivial finite discriminant data (`discriminant_factors`,
`discriminant_basis_lifts`, `discriminant_quadratic_gram`, `discriminant_generators`,
`coset_representatives`, `image_generators`, `quotient_*`) is returned unchanged.

## 4. The finite-lattice result remains mathematically correct

**Original clause.** *Check the finite-lattice result remains mathematically correct.*

**Route and evidence.** `test_a_finite_lattice_keeps_an_integer_kernel_order` checks
$L=\langle 2\rangle$: factors `[2]`, image order 1, $O(L)$ order 2, integer kernel
`int(kernel) == 2` and `kernel * image_order == lattice.orthogonal_group().cardinality()`.
`test_the_hyperbolic_plane_is_indefinite_with_a_finite_kernel` checks that $U$ is indefinite
with signature $(1,1)$ but finite $|O(U)|=4$, hence an integer kernel 4; infinitude is the
lattice's, not a consequence of indefiniteness. Both are in the run above (`4 passed in
6.37s`). The finite consumer module remains green: `just test --no-time-gates
tests/lattices/test_lattice_database_owner_contracts.sage` gave `12 passed in 34.34s`,
including `test_a2_orbit_and_discriminant_certification_data_are_owned_by_the_lattice` and
`test_discriminant_sequence_retains_a_nontrivial_pointed_coset_quotient`. The ordinary
`just test` run of that module also had all 12 tests passing; its nonzero status came from a
pre-existing 28.21 s call against the 20 s suite budget on
`test_primitive_orbit_series_counts_primitive_isotropic_lines`, outside this change. The
separate `diag(2,10)` timeout is unchanged from the pre-repair implementation, as recorded on
d462427f0, and remains outside this repair.
