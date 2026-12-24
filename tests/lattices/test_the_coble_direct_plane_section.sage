r"""The Coble plane class index uses the full integral stabilizer (#636).

For a primitive isotropic plane ``P``, DSH Lemma 3.6 uses the discriminant
image of ``Stab_{O(L)}(P)`` as the right-hand group.  The finite class index is
therefore ``[F:S]``, where ``F`` stabilizes the finite plane class and ``S``
is the image of that full integral stabilizer.  A character condition defining
another subgroup of ``O(L)`` must not replace this right-hand group by its own
character target.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403


def test_the_plane_class_index_of_two_scaled_planes_is_the_full_stabilizer_index() -> None:
    r"""``U(2) + U(2)``: the class ``<[e/2], [e'/2]>`` is one of six, so both groups have order ``72 / 6 = 12``.

    The split quadratic space of dimension four over ``F_2`` has six maximal totally singular planes,
    three in each ruling, on which ``O(q)``, of order 72, is transitive.  The right-hand group is the
    full stabilizer's image, of order 12; the character ``(rho, sn)`` of ``Otilde+`` has a larger target.
    """
    lattice = NamedLattices.U_2 + NamedLattices.U_2
    basis = tuple(lattice.module_generators())
    plane = lattice.primitive_isotropic_subobject(basis[0], basis[2])
    assert int(plane.stabilizer_discriminant_image().cardinality()) == 12
    quotient = lattice.stable_positive_orthogonal_group().finite_character_quotient()
    _classes, finite_order, image_order, index = quotient.plane_class_index(plane)
    assert int(finite_order) == 12
    assert int(image_order) == 12
    assert index == 1


@pytest.mark.hard_computation(push_case="test_the_plane_class_index_of_two_scaled_planes_is_the_full_stabilizer_index")
def test_the_coble_plane_class_index_is_the_full_stabilizer_index() -> None:
    r"""The character route returns the index computed by the plane's full parabolic."""
    lattice = NamedLattices.Tco
    h, ep, fp = (lattice.module_generator(label) for label in ("h", "ep", "fp"))
    a = {position: lattice.module_generator(f"a{position}") for position in range(1, 9)}
    plane = lattice.primitive_isotropic_subobject(
        2*h - fp + 2*a[1] + 2*a[2] + 2*a[3] + 4*a[4] + 3*a[5]
        + 3*a[6] + 2*a[7] + a[8],
        ep + fp - 2*a[1] - 3*a[2] - 4*a[3] - 6*a[4] - 5*a[5]
        - 4*a[6] - 3*a[7] - 2*a[8],
    )
    finite_order = plane.stabilizer_discriminant_image_orders()[0]
    image_order = 247726080
    expected = int(finite_order) // int(image_order)
    quotient = lattice.stable_positive_orthogonal_group().finite_character_quotient()
    classes, actual_finite_order, actual_image_order, actual = quotient.plane_class_index(plane)
    assert actual_finite_order == finite_order
    assert actual_image_order == image_order
    assert actual == expected
