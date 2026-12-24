r"""The Coble positive-kernel character image is computed from direct lifts (#636).

``T_Co`` is even, indefinite and 2-elementary, so Nikulin, Math. USSR-Izv. 14
(1980), Theorem 3.6.3 makes its discriminant representation surjective.  The
reflection in the norm-two generator ``h`` is the identity on the discriminant
and has negative real-spinor sign (Gritsenko--Hulek--Sankaran, §1).  The joint
character image of ``O(T_Co)`` used by ``Otilde+(T_Co)`` is therefore the full
product of the discriminant orthogonal group and the sign group.  This exact
order assertion is independent of the later full-plane-row acceptance run.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403


@pytest.mark.hard_computation(push_case="test_the_positive_character_image_of_a_scaled_plane_is_the_full_product")
def test_the_coble_positive_character_image_is_the_full_product() -> None:
    r"""The direct construction realizes the whole discriminant/sign image."""
    lattice = NamedLattices.Tco
    reflection = lattice.reflection(lattice.module_generator("h"))
    assert reflection in lattice.stable_orthogonal_group()
    assert reflection not in lattice.O_plus()
    quotient = lattice.stable_positive_orthogonal_group().finite_character_quotient()
    assert quotient.image_order() == 2 * lattice.discriminant_group().O().cardinality()


def test_the_positive_character_image_of_a_scaled_plane_is_the_full_product() -> None:
    r"""``<2> + U(2)``: the image is all of ``O(q) x {1, -1}``, of order four, by the same route."""
    lattice = Lattices(ZZ)([[2]]) + NamedLattices.U_2
    labels = tuple(lattice.module_generating_set())
    reflection = lattice.reflection(lattice.module_generator(labels[0]))
    assert reflection in lattice.stable_orthogonal_group()
    assert reflection not in lattice.O_plus()
    quotient = lattice.stable_positive_orthogonal_group().finite_character_quotient()
    assert lattice.discriminant_group().O().cardinality() == 2
    assert quotient.image_order() == 4
