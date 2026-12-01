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

from sage_extensions.all import *


def test_the_positive_coble_public_plane_prefix_and_class_index() -> None:
    lattice = NamedLattices.Tco
    subgroup = lattice.stable_positive_orthogonal_group()
    rows = iter(subgroup.cusps(2))
    selected = tuple(next(rows) for _ in range(4))
    assert sum(True for _ in selected) == 4
    assert sum(True for _ in {cusp.span() for cusp in selected}) == 4
    quotient = subgroup.finite_character_quotient()
    for cusp in selected:
        plane = cusp.representative()
        assert plane.is_primitive() is True
        assert plane.is_totally_isotropic()
        assert int(plane.module_rank()) == 2
    plane = selected[-1].representative()
    family = tuple(quotient.certified_parabolic_generators(plane))
    assert sum(True for _ in family) == 28
    for generator in family:
        assert generator.domain().gram_tensor().pullback(generator) == generator.domain().gram_tensor()
    classes, finite_order, image_order, index = quotient.plane_class_index(plane)
    assert finite_order == 1981808640
    assert image_order == 247726080
    assert index == 8
