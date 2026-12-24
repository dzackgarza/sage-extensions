r"""One actual Coble kernel edge carries its two public transporters (#381).

The primitive plane is the specimen of
``test_the_coble_plane_row_and_the_building_incidence.sage``: with `h` the
`<2>` generator, `ep,fp` the `U(2)` pair and `a1,...,a8` the simple roots of
`E8(-2)`, its two isotropic generators are `ep+fp-(a1+...+a8)` and
`2h-(a1+a2+2a3+...+2a7)`.  The second generator spans the line.  The ambient
isometry is the product of the reflection in `h` and the reflection in
`ep+fp`: it moves the flag and lies outside both kernel groups.

For each group the public equivalence operation must return a line transporter
`a` and a plane transporter `b`.  Their composite `b*a^-1` lies in that group
and carries the base line into the base plane.  This is the unit of the public
incidence certificate, without enumerating a line, plane or incidence row.
"""

from sage_extensions.all import *  # noqa: F401,F403
import pytest


def _coble_line_and_plane(lattice):
    labels = tuple(lattice.module_generating_set())

    def vector(coefficients):
        total = lattice.zero()
        for label, coefficient in zip(labels, coefficients, strict=True):
            if coefficient:
                total = total + coefficient * lattice.module_generator(label)
        return total

    first = vector([0, 1, 1, -1, -1, -1, -1, -1, -1, -1, -1])
    second = vector([2, 0, 0, -1, -1, -2, -2, -2, -2, -2, 0])
    line = lattice.primitive_isotropic_subobject(second)
    plane = lattice.primitive_isotropic_subobject(first, second)
    line.inclusion().factor_through(plane.inclusion())
    assert line.is_primitive() and plane.is_primitive()
    return labels, line, plane


def _assert_public_kernel_edge(subgroup, lattice, labels, line, plane):
    h_reflection = lattice.reflection(lattice.module_generator(labels[0]))
    u_reflection = lattice.reflection(
        lattice.module_generator(labels[1]) + lattice.module_generator(labels[2])
    )
    ambient = h_reflection * u_reflection
    assert ambient not in subgroup
    moved_line = ambient.transport_isotropic_object(line)
    moved_plane = ambient.transport_isotropic_object(plane)
    moved_line.inclusion().factor_through(moved_plane.inclusion())

    quotient = subgroup.finite_character_quotient()
    quotient.register_isotropic_transport(moved_line, line, ambient)
    quotient.register_isotropic_transport(moved_plane, plane, ambient)

    a = subgroup.isotropic_equivalence_witness(moved_line, line)
    assert a is not None and a in subgroup
    b = subgroup.isotropic_equivalence_witness(moved_plane, plane)
    assert b is not None and b in subgroup

    witness = b * ~a
    assert witness in subgroup
    carried = witness.transport_isotropic_object(line)
    carried.inclusion().factor_through(plane.inclusion())


@pytest.mark.timeout(240)
@pytest.mark.hard_computation(push_case="test_a_cusp_names_its_plane_by_span.sage::test_a_cusp_names_its_plane_and_the_lift_its_row_registered_for_it")
def test_the_coble_stable_kernel_edge_has_its_transporters() -> None:
    lattice = NamedLattices.Tco
    labels, line, plane = _coble_line_and_plane(lattice)
    _assert_public_kernel_edge(lattice.stable_orthogonal_group(), lattice, labels, line, plane)


@pytest.mark.timeout(240)
@pytest.mark.hard_computation(push_case="test_a_cusp_names_its_plane_by_span.sage::test_a_cusp_names_its_plane_and_the_lift_its_row_registered_for_it")
def test_the_coble_positive_stable_kernel_edge_has_its_transporters() -> None:
    lattice = NamedLattices.Tco
    labels, line, plane = _coble_line_and_plane(lattice)
    subgroup = lattice.stable_orthogonal_group().intersection(lattice.O_plus())
    _assert_public_kernel_edge(subgroup, lattice, labels, line, plane)
