r"""Archived definite-genus representatives and mass on the live genus owner.

The archived integral-lattice genus object exposed a representative, all class
representatives, class number, determinant, and Smith--Minkowski--Siegel mass.
For the even unimodular ``E8`` genus there is one class, so its mass is exactly
the reciprocal of the full orthogonal-group order.
"""

import pytest

from sage_extensions.all import *


@pytest.mark.parametrize(
    "root_type, determinant",
    [
        pytest.param("D4", 4, id="D4"),
        pytest.param(
            "E8",
            1,
            id="E8",
            marks=pytest.mark.hard_computation(push_case="the same test at D4"),
        ),
    ],
)
def test_an_archived_one_class_genus_has_one_owned_representative(root_type, determinant) -> None:
    lattice = Lattices(ZZ)(root_type)
    genus = lattice.genus()
    representatives = genus.representatives()

    assert genus.exists()
    assert genus.determinant() == determinant
    assert genus.class_number() == 1
    assert representatives.cardinality() == 1
    assert representatives[0].genus() == genus
    assert representatives[0].is_isometric(lattice) is True

    representative = genus.representative()
    assert representative.genus() == genus
    assert representative.is_isometric(lattice) is True


def test_archived_e8_genus_mass_is_the_reciprocal_orthogonal_group_order() -> None:
    lattice = Lattices.E8
    genus = lattice.genus()
    orthogonal_order = lattice.O().cardinality().finite_value()

    assert orthogonal_order == 696729600
    assert genus.mass() == QQ(1) / orthogonal_order
