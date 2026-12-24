r"""Plane and flag orbits of the real-spinor-positive degree-two Coble subgroup.

On ``T_Co = <2> + U(2) + E8(-2)`` (Dolgachev--Kondo, Izv. Math. 77:3
(2013), equation (3.6), printed p. 513), let ``R`` stabilize the discriminant
summand ``A_{U(2)}`` and let ``H = R cap O^+(T_Co)``.  Here ``O^+`` is the
kernel of the real spinor norm, not a determinant condition.  DSH Lemma 3.6,
arXiv:2302.01679v2, p. 22, reduces the plane and flag splittings to the
complete integral parabolics.  The independent degree-two Coble classification
has four line, seven plane and thirteen flag orbits for this restricted group.
"""

from sage_extensions.all import *  # noqa: F401,F403
import pytest


def _classes(lattice):
    return {
        label: lattice.discriminant_class(lattice.primitive_dual(lattice.module_generator(label)))
        for label in lattice.module_generating_set()
    }


def _decomposition(lattice):
    form = lattice.discriminant_group()
    classes = _classes(lattice)
    closure = {form.zero()}
    for generator in (classes["ep"], classes["fp"]):
        closure |= {element + generator for element in closure}
    return frozenset(closure)


def _restricted_group(lattice):
    point = _decomposition(lattice)
    full = lattice.Aut().discriminant_point_stabilizer(point)
    return point, full, full.intersection(lattice.O_plus())


def _assert_discriminant_point_preserved(isometry, point) -> None:
    action = isometry.discriminant_morphism()
    assert frozenset(action(class_) for class_ in point) == point


def _base_plane(lattice):
    h = lattice.module_generator("h")
    ep = lattice.module_generator("ep")
    fp = lattice.module_generator("fp")
    roots = tuple(lattice.module_generator(f"a{position}") for position in range(1, 9))
    first = ep + fp - sum(roots)
    second = 2 * h - roots[0] - roots[1] - 2 * sum(roots[2:7])
    return lattice.primitive_isotropic_subobject(first, second)


def _assert_primitive_plane(lattice, plane) -> None:
    assert plane.inclusion().codomain() is lattice
    assert plane.module_rank() == cardinal(2)
    assert plane.is_primitive() is True
    assert plane.gram_tensor() == plane.gram_tensor().parent().zero()


def _assert_line_in_plane(line, plane) -> None:
    assert line.is_primitive() is True
    assert plane.is_primitive() is True
    line.inclusion().factor_through(plane.inclusion())


@pytest.mark.timeout(600)
def test_the_restricted_group_excludes_negative_stabilizers_and_admits_their_positive_products() -> None:
    lattice = NamedLattices.Tco
    point, full, restricted = _restricted_group(lattice)
    plane = _base_plane(lattice)
    negative = next(
        generator
        for generator in plane.parabolic_stabilizer_generators()
        if generator.discriminant_morphism().is_one()
        and not lattice.O_plus().preimage_morphism()(generator).is_one()
    )
    transport = lattice.reflection(lattice.module_generator("h"))
    transported_plane = transport.transport_isotropic_object(plane)
    transported_negative = transport * negative * ~transport

    for isometry in (negative, transport, transported_negative):
        assert isometry in full
        assert isometry not in lattice.O_plus()
        assert isometry not in restricted
        isometry.validate_form_preservation(check=True)
        _assert_discriminant_point_preserved(isometry, point)
    assert negative.transport_isotropic_object(plane) == plane
    assert transported_negative.transport_isotropic_object(transported_plane) == transported_plane

    positive_product = negative * transported_negative
    corrected_transport = transport * negative
    for isometry in (positive_product, corrected_transport):
        assert isometry in restricted
        isometry.validate_form_preservation(check=True)
        _assert_discriminant_point_preserved(isometry, point)
    assert corrected_transport.transport_isotropic_object(plane) == transported_plane
    assert corrected_transport.discriminant_morphism() == transport.discriminant_morphism()


@pytest.mark.timeout(600)
def test_the_restricted_group_has_seven_primitive_planes_and_thirteen_exact_flag_incidences() -> None:
    lattice = NamedLattices.Tco
    _point, _full, restricted = _restricted_group(lattice)
    quotient = restricted.finite_character_quotient()

    planes = restricted.isotropic_orbit_representatives(2)
    incidences = restricted.tits_building_incidence()
    lines = restricted.cusps(1)
    plane_cusps = restricted.cusps(2)

    assert lines.cardinality() == cardinal(4)
    assert planes.cardinality() == cardinal(7)
    assert plane_cusps.cardinality() == cardinal(7)
    assert incidences.cardinality() == cardinal(13)

    for plane in planes:
        _assert_primitive_plane(lattice, plane)
        classes, finite_order, image_order, index = quotient.plane_class_index(plane)
        assert cardinal(sum(1 for _ in classes)) == cardinal(4)
        assert finite_order == image_order * index
        assert index >= 1
        restricted_stabilizer = restricted.stabilizer(plane)
        assert restricted_stabilizer.supergroup() is restricted
        for generator in quotient.certified_parabolic_generators(plane):
            generator.validate_form_preservation(check=True)
            assert generator.transport_isotropic_object(plane) == plane

    retained = tuple(incidences)
    for incidence in retained:
        line, plane = incidence.flag().terms()
        _assert_line_in_plane(line, plane)
        _assert_primitive_plane(lattice, plane)
        assert incidence.line_transporter() in restricted
        assert incidence.plane_transporter() in restricted
        witness = incidence.plane_transporter() * ~incidence.line_transporter()
        assert witness in restricted
        witness.validate_form_preservation(check=True)
        moved_line = witness.transport_isotropic_object(
            incidence.line_cusp().representative()
        )
        _assert_line_in_plane(moved_line, incidence.plane_cusp().representative())
        assert incidence.stabilizer().supergroup() is restricted
        assert incidence.line_cusp() in lines
        assert incidence.plane_cusp() in plane_cusps
        incidence.release_flag()

    line_vertices = {incidence.line_cusp() for incidence in retained}
    plane_vertices = {incidence.plane_cusp() for incidence in retained}
    assert all(cusp in line_vertices for cusp in lines)
    assert all(cusp in plane_vertices for cusp in plane_cusps)
