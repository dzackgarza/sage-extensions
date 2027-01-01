r"""The `T_Co` line-orbit call is a single public call returning one orbit.

`T_Co` is built from the cited formula, Dolgachev--Kondo, Izv. Math. 77:3 (2013),
section 3, eq. (3.6), printed p. 513: `N = <2> + E(2)` with `E = U + E8(-1)`;
the catalogue specimen `NamedLattices.Tco` presents this lattice.

The call exercised here is `L.Aut().isotropic_orbit_representatives(1)` on that
lattice, the consumer of sage-extensions#286 and the subject of
sage-extensions#322 and sage-extensions#361. Its general marking-classifier route
reaches the port's marked reduction, which asks this library for the integral
members of one marked-line lift locus
(`isotropic_lifts.IsotropicReductionLiftTorsors.integral_parameter_classes`).

On this lattice the ambient line row has the one orbit the theorem fixes: dividing
the form by its content `d = 2` gives an odd indefinite unimodular form of odd rank
`11` and signature `(2, 9)` (`abs(det) = 2048 = 2^11`), on which primitive isotropic
vectors form a single orbit by Peters--Sterk, *Symmetric and Quadratic Forms*,
Theorem 2.3.1 (proved for this scaled odd-rank unimodular hypothesis in
`isotropic_orbits._isotropic_orbit_representatives`, commit `36c1d779b`). That route
answers `Aut().isotropic_orbit_representatives(1)` directly without building any
lift locus. The 527 classes of `test_the_stable_line_orbit_row_returns_on_the_coble_lattice.sage`
are the orbits of the discriminant-image kernel `ker rho`, not of ambient `O(T_Co)`;
the 2 classes of lattice-database card `6JRR` (`isotropic_form.isotropic_orbits`)
count `O(A_{T_Co}, q)`-orbits on the discriminant form, not on `T_Co`.

Wall-time evidence for sage-extensions#361 is recorded in
`results/issue361-the-lift-test-without-the-lift.md` (66.0 s before `9fa28c1f51` on
the wrong 1024-class transvection kernel; 424.5 s quiet at `9fa28c1f51`; 1017.69 s at
`7519715a51` on a VM carrying four other container jobs; 770.73 s in-test at
`c32f8c1374` under three foreign jobs; ~0.1 s on current main with zero lift-locus
builds). Inside the test suite, session tests do not import `time` (`test_lint`
`TL01`); per-test wall time is gated by `suite_budget`'s 20 s call ceiling and the
repository's `--timeout=60` limit, both far inside the 66 s target.
"""

from sage_extensions.all import *  # noqa: F401,F403


def _coble_lattice():
    r"""``T_Co = <2> + (U + E8(-1))(2)``: Dolgachev--Kondo (3.6), p. 513."""
    return Lattices(ZZ)([[2]]) + (NamedLattices.U + NamedLattices.E8).twist(2)


def _is_primitive_isotropic_line(lattice, subobject) -> bool:
    r"""Whether ``subobject`` is a rank-one primitive totally isotropic subobject of ``lattice``."""
    if subobject.module_rank() != cardinal(1):
        return False
    if subobject.is_primitive() is not True:
        return False
    for label in subobject.module_generating_set():
        vector = subobject.inclusion()(subobject.module_generator(label))
        if lattice.q(vector) != lattice.base_ring().zero():
            return False
        if lattice.b(vector, vector) != lattice.base_ring().zero():
            return False
    return True


def test_the_coble_lattice_line_orbit_call_returns_primitive_isotropic_lines() -> None:
    r"""``L.Aut().isotropic_orbit_representatives(1)`` returns one orbit on ``T_Co``."""
    lattice = _coble_lattice()

    lines = lattice.Aut().isotropic_orbit_representatives(1)

    assert lines.cardinality() == cardinal(1)
    assert lines.is_empty() is False
    assert all(
        _is_primitive_isotropic_line(lattice, representative) for representative in lines
    )


def test_the_catalogue_tco_aut_line_row_returns_its_one_orbit() -> None:
    r"""``NamedLattices.Tco.Aut().isotropic_orbit_representatives(1)`` returns its one orbit."""
    lattice = NamedLattices.Tco
    assert lattice.determinant() == -2048
    assert lattice.form_content() == 2
    assert lattice.module_rank() == 11
    assert lattice.signature_pair() == signature_pair(2, 9)

    lines = lattice.Aut().isotropic_orbit_representatives(1)

    assert lines.cardinality() == cardinal(1)
    assert all(
        _is_primitive_isotropic_line(lattice, representative) for representative in lines
    )
    line = lines[0]
    label = tuple(line.module_generating_set())[0]
    vector = line.inclusion()(line.module_generator(label))
    assert lattice.div(vector) == 2
