r"""The positive Coble plane row begins with genuine transported planes (#637).

The unique ambient orbit is transitive under ``O^+(T_Co)``
(``thm:plane-transitivity-tco``).  Its real-spinor-positive discriminant-kernel
classes are the double cosets of Dutour Sikiri\'c--Hulek,
arXiv:2302.01679v2, Lemma 3.6, with the full integral plane stabilizer as the
right group.  The direct right-coset section has eight classes over each finite
plane (``thm:coble-plane-stabilizer-image``), so a short public prefix already
requires primitive rank-two isotropic support, distinct spans and an exact
finite class index.
"""

import pytest

from sage_extensions.all import *


def _read_the_prefix(lattice, planes, generators):
    r"""The first four planes of `lattice`'s positive kernel row; the last one's class index.

    Returns `(finite order, image order, index)` at the last plane read, after asserting
    that the planes are primitive isotropic of rank two with distinct spans and that the
    certified family at the last one consists of `generators` isometries.
    """
    subgroup = lattice.stable_positive_orthogonal_group()
    rows = iter(subgroup.cusps(2))
    selected = tuple(next(rows) for _ in range(planes))
    assert sum(True for _ in {cusp.span() for cusp in selected}) == planes
    quotient = subgroup.finite_character_quotient()
    for cusp in selected:
        plane = cusp.representative()
        assert plane.is_primitive() is True
        assert plane.is_totally_isotropic()
        assert int(plane.module_rank()) == 2
    plane = selected[-1].representative()
    family = tuple(quotient.certified_parabolic_generators(plane))
    assert sum(True for _ in family) == generators
    for generator in family:
        assert generator.domain().gram_tensor().pullback(generator) == generator.domain().gram_tensor()
    _classes, finite_order, image_order, index = quotient.plane_class_index(plane)
    return finite_order, image_order, index


def test_the_rank_five_coble_shape_has_its_public_plane_prefix_and_class_index() -> None:
    r"""`<2> + U(2) + U(2)`: `T_Co = <2> + U(2) + E_8(-2)` with `U(2)` in place of `E_8(-2)`."""
    lattice = NamedLattices.Z_2 + NamedLattices.U_2 + NamedLattices.U_2
    finite_order, image_order, index = _read_the_prefix(lattice, planes=4, generators=21)
    assert finite_order == 12
    assert image_order * index == finite_order


@pytest.mark.hard_computation(
    push_case="test_the_rank_five_coble_shape_has_its_public_plane_prefix_and_class_index"
)
def test_the_positive_coble_public_plane_prefix_and_class_index() -> None:
    finite_order, image_order, index = _read_the_prefix(
        NamedLattices.Tco, planes=4, generators=28
    )
    assert finite_order == 1981808640
    assert image_order == 247726080
    assert index == 8
