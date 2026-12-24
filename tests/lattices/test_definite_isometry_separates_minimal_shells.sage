r"""A definite isometry decision separates two lattices of one genus whose minimal shells differ.

The orthogonal complements of the primitive vectors (-1, -5, 0, ..., 0) and
(-2, -3, -1, 1, 1, -2, -2, -2, 2, -1) of square 10 in the even unimodular lattice of signature
(1, 9) (Brandhorst--Gonzalez-Alonso's E10 Gram) are definite of rank 9 and determinant 10, and lie
in one genus. The Gram matrices below are those complements, negated and LLL-reduced. The first is
`E_8 + <10>`, with the 240 roots of `E_8`; the second has 128 vectors of square 2, the roots of
`E_7 + A_1` (J. H. Conway and N. J. A. Sloane, *Sphere packings, lattices and groups*, Ch. 4,
Table 4.10). An isometry preserves the set of minimal vectors, so they are not isometric. The
second does not split by Kneser's construction (its root span does not split off orthogonally), so
no summand-by-summand decision applies, and PARI's `qfisom` on the whole pair enumerates every
vector of `E_8 + <10>` up to square 10.
"""

import pytest

from sage_extensions.all import *

E8_PLUS_10 = [
    [2, -1, 1, -1, -1, -1, 1, 1, 0],
    [-1, 2, 0, 0, 0, 1, -1, -1, 0],
    [1, 0, 2, 0, -1, -1, 1, 1, 0],
    [-1, 0, 0, 2, 1, 0, 0, 0, 0],
    [-1, 0, -1, 1, 2, 1, -1, 0, 0],
    [-1, 1, -1, 0, 1, 2, -1, -1, 0],
    [1, -1, 1, 0, -1, -1, 2, 1, 0],
    [1, -1, 1, 0, 0, -1, 1, 2, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 10],
]
E7_PLUS_A1_GLUED = [
    [2, -1, 1, -1, -1, -1, -1, 0, 1],
    [-1, 2, 0, 0, 0, 1, 1, 0, -1],
    [1, 0, 2, 0, -1, -1, -1, 0, 1],
    [-1, 0, 0, 2, 1, 0, 0, 0, 0],
    [-1, 0, -1, 1, 2, 1, 0, 0, -1],
    [-1, 1, -1, 0, 1, 2, 1, 0, -1],
    [-1, 1, -1, 0, 0, 1, 2, 0, -1],
    [0, 0, 0, 0, 0, 0, 0, 2, 0],
    [1, -1, 1, 0, -1, -1, -1, 0, 4],
]


def test_complements_of_two_square_ten_vector_orbits_in_e10_are_not_isometric() -> None:
    first = Lattices(ZZ)(E8_PLUS_10)
    second = Lattices(ZZ)(E7_PLUS_A1_GLUED)
    assert first.genus() == second.genus()

    assert first.is_isometric_to(second) is False


def test_large_integral_forms_with_different_minima_are_not_isometric() -> None:
    r"""Scaling preserves the distinct minima of two forms of determinant 23.

    The forms 2x²+2xy+12y² and 4x²+2xy+6y² have the same genus but
    minima two and four, as documented in test_definite_isometry_witnesses.
    Multiplying both forms by 2^60 preserves both facts.
    """
    scale = ZZ(2) ** 60
    first = Lattices(ZZ)(((2 * scale, scale), (scale, 12 * scale)))
    second = Lattices(ZZ)(((4 * scale, scale), (scale, 6 * scale)))
    assert first.genus() == second.genus()
    assert first.is_isometric_to(second) is False


@pytest.mark.hard_computation(push_case="test_complements_of_two_square_ten_vector_orbits_in_e10_are_not_isometric")
def test_complements_of_two_square_twenty_six_vector_orbits_in_e10_are_not_isometric() -> None:
    r"""The degree-26 complements have root systems E8 and E7 + A1.

    Replace the marked vectors above by (-1, -13, 0, ..., 0) and
    (-2, -7, -1, 1, 1, -2, -2, -2, 2, -1). Their positive definite
    complements have the same matrices except for the final diagonal
    entries, 26 and 8 respectively. The different root counts obstruct
    an isometry, despite equal genera.
    """
    first_gram = [row[:] for row in E8_PLUS_10]
    second_gram = [row[:] for row in E7_PLUS_A1_GLUED]
    first_gram[8][8] = 26
    second_gram[8][8] = 8
    first = Lattices(ZZ)(first_gram)
    second = Lattices(ZZ)(second_gram)
    assert first.genus() == second.genus()
    assert first.is_isometric_to(second) is False
