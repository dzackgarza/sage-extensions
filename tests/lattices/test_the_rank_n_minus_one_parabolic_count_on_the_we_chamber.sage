r"""The rank-(n - 1) parabolic count on the W_e chamber equals the vertex count (#355).

**The criterion and the call it names.**  Vinberg's finite-volume criterion
(E. B. Vinberg, *The groups of units of certain quadratic forms*, Mat. Sb. 87
(129) (1972), the English translation Math. USSR Sb. 16 (1972), No. 1,
Proposition 1, printed p. 22): the ideal vertices of a finite-volume chamber
are in bijection with the parabolic subdiagrams of rank \\(n - 1\\) — one per
vertex at infinity, \\(n\\) the dimension of the Lobachevskii space.  In
Vinberg's sense a parabolic subdiagram is a disjoint union of connected affine
diagrams, and its rank is its vertex count less its component count, which is
the rank of its Gram matrix; the call the criterion names is
``parabolic_subdiagrams_of_rank``, and it returns that family — connected or
not — for the rank asked for.

**What is asserted.**  Exactly the proved facts, on a chamber in ``H^3`` whose
vertices are known by hand and on the card's: the call's count on the card's
chamber equals the sum of the card's ``parabolic_orbits`` sizes; and each
returned subdiagram is the orthogonal-wall subdiagram of one of the chamber's
own ideal rays, so the family the call returns is the chamber's ideal vertices.

**The card field.**  Card `0125`'s ``integral.cusp_chambers['g-e']`` row states
no ``ideal_vertices`` count: the source prints four labelled classes
(Fig. 5, p. 20) and the row stores them as ``parabolic_orbits`` of sizes
1, 2, 2 and 4, which sum to nine.  The count is read from the card by tag and
never typed here, and the lattice and the walls are read from the same row.
"""

import pytest

from sage_extensions.all import *


def card_0125():
    r"""Return card ``0125``'s row, read by tag from the digest."""
    return card("parabolic_subdiagrams", "0125")


def _assert_the_family_is_the_ideal_rays(lattice, roots, diagram, family) -> None:
    r"""The vertex sets of ``family`` are the sets of walls orthogonal to one isotropic ray of the chamber."""
    correlation = lattice.algebraic_correlation_morphism()
    cone = lattice.rational_polyhedral_cone(
        tuple(correlation(root) for root in roots), wall_roots=roots, complete=True
    )
    rays = tuple(
        lattice(tuple(int(entry) for entry in ray)) for ray in cone.primitive_rays()
    )
    ideal = {
        frozenset(
            index for index, wall in enumerate(roots) if lattice.b(ray, wall) == 0
        )
        for ray in rays
        if lattice.q(ray) == 0
    }
    labels = tuple(diagram.index_set())
    positions = {
        frozenset(labels.index(vertex) for vertex in subdiagram.index_set())
        for subdiagram in family
    }
    assert positions == ideal


def test_the_rank_two_parabolics_of_a_double_pyramid_are_its_ideal_vertices() -> None:
    r"""Six walls of ``<1> + <-1>^3``: three ideal vertices of type ``A1~ + A1~``, and two finite ones.

    The walls ``e_i`` and ``e_0 - e_i - e_j`` cut out a right-angled double pyramid over an ideal
    triangle in ``H^3``.  Four walls meet at each ideal vertex and three at each apex, so a
    count that took every vertex, or only connected affine diagrams, would differ from three.
    """
    lattice = Lattices(ZZ)([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]])
    e = tuple(lattice.module_generators())
    roots = (
        e[1], e[2], e[3], e[0] - e[1] - e[2], e[0] - e[1] - e[3], e[0] - e[2] - e[3],
    )
    diagram = CoxeterDiagrams().from_roots(roots)
    family = diagram.parabolic_subdiagrams_of_rank(2)

    assert family.cardinality() == cardinal(3)
    assert all(subdiagram.index_set().cardinality() == cardinal(4) for subdiagram in family)
    _assert_the_family_is_the_ideal_rays(lattice, roots, diagram, family)


@pytest.mark.hard_computation(push_case="test_the_rank_two_parabolics_of_a_double_pyramid_are_its_ideal_vertices")
def test_the_rank_n_minus_one_parabolic_count_equals_the_ideal_vertex_count() -> None:
    r"""The count is the sum of the card's orbit sizes, and each member is an ideal vertex's walls."""
    stated = card_0125()
    lattice = Lattices(ZZ)(stated["gram"])
    row = stated["rows"]["g-e"][0]
    roots = tuple(lattice(entry) for entry in row["walls"])
    diagram = CoxeterDiagrams().from_roots(roots)

    # The criterion's rank: the Lobachevskii dimension less one.
    hyperbolic_dimension = int(lattice.signature_pair().second())
    family = diagram.parabolic_subdiagrams_of_rank(hyperbolic_dimension - 1)

    # The count: the sum of the card's parabolic_orbits sizes.
    assert int(family.cardinality()) == sum(
        1 for orbit in row["parabolic_orbits"] for subdiagram in orbit
    )

    _assert_the_family_is_the_ideal_rays(lattice, roots, diagram, family)
