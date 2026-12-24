r"""``primitive_orbit_series`` returns on the catalogued lattices of the certify run (#345, #375).

An indefinite lattice has no bounded positive or negative fibre, so the series
reduces to its ``constant`` term: the orbits of primitive isotropic *lines* under
``O``, ``SO``, ``Otilde``, ``SOtilde`` and their ``+`` pieces, which is the cusp
count a Baily-Borel boundary is made of.  On a lattice that contains a hyperbolic
plane those orbits exist, so the call must return them.  A definite lattice has
no isotropic line at all and states its rows in the norm counts ``z`` and ``w``.

The cards are of ``dzackgarza/lattice-database`` read by tag: ``0016`` is the
hyperbolic plane ``U`` (rank 2, signature ``(1, 1)``), ``0012`` is ``A2``
(rank 2, positive definite) and ``026E`` is ``U + D4(-1) + A1(-1)`` (rank 7,
signature ``(1, 6)``).  ``0016`` and ``0012`` are the two cards of the database's
own certify test
(``tests/test_certify_process.py::test_a_search_that_never_ends_does_not_hold_back_other_cards``),
whose ``integral.primitive_orbits`` field is this call: that run stopped inside
this series on ``0016`` at a revision before the divided-class loop solved the
vanishing case of ``a b = -q(w)/(2 h)``, which is #375.  Each lattice is built
from the card's own ``gram_tensor``, and every term the call returns -- the line
count ``constant`` and the norm rows ``z`` and ``w`` -- is compared with the
card's ``integral.primitive_orbits`` row for the same subgroup, so no count here
is typed.

A row the card does not state is recorded, not asserted: the cards state all
eight subgroups for these three lattices today, and the check below is that each
stated row is compared.
"""

import pytest

from sage_extensions.all import *

# The two cards the database's certify run holds, and the rank-seven specimen.
CERTIFIED = ("0016", "0012")
CATALOGUED = CERTIFIED + ("026E",)


def stated_series(tag):
    r"""The card ``tag``'s primitive-orbit rows, read by tag from the digest."""
    return card("primitive_orbit_series", tag)


def catalogued_lattice(tag):
    r"""The lattice card ``tag`` states, built from its own Gram matrix."""
    return Lattices(ZZ)(stated_series(tag)["gram"])


@pytest.mark.parametrize(
    "tag",
    [
        *CERTIFIED,
        pytest.param("026E", marks=pytest.mark.hard_computation(push_case="the same test at 0016, and test_primitive_orbit_series_on_indefinite_lattices.sage::test_the_rank_three_series_counts_the_cusps_of_gamma_zero")),
    ],
)
def test_the_series_returns_on_every_catalogued_lattice(tag) -> None:
    r"""The call returns, and each term is the card's own row for that subgroup.

    ``026E`` contains ``U`` and ``0016`` is ``U``, so each has primitive isotropic
    vectors: the ``O`` row's ``constant`` is positive on both, which keeps the
    comparison from holding of two empty series.  ``0012`` is definite, so the
    card states its ``constant`` as zero and its orbits in ``z``; there the
    non-vacuous term is the positive norm count the card states, which the call
    returns.
    """
    stated = stated_series(tag)
    lattice = catalogued_lattice(tag)
    series = lattice.primitive_orbit_series()

    assert int(lattice.module_rank()) == int(stated["rank"])
    for subgroup, row in stated["rows"].items():
        assert int(series[subgroup]["constant"]) == int(row["constant"]), (tag, subgroup)
        assert [int(entry) for entry in series[subgroup]["z"]] == row["z"], (tag, subgroup)
        assert [int(entry) for entry in series[subgroup]["w"]] == row["w"], (tag, subgroup)
    lines = int(series["O"]["constant"])
    if lattice.is_definite():
        assert lines == 0, tag
        assert sum(int(entry) for entry in series["O"]["z"]) > 0, tag
    else:
        assert lines > 0, tag


def test_the_catalogued_lattices_are_the_ones_the_cards_name() -> None:
    r"""The card's rank, signature and defining form are the lattice's, so the comparison is about that lattice.

    A rank-and-signature check alone would not say the Gram matrix was read: the
    determinant and the diagonal of the form are compared too, and for ``0016``
    the lattice is checked to be the hyperbolic plane by an explicit isotropic
    basis vector of divisibility one.
    """
    for tag in CATALOGUED:
        stated = stated_series(tag)
        lattice = catalogued_lattice(tag)
        basis = tuple(lattice.module_generators())

        assert int(lattice.module_rank()) == int(stated["rank"])
        assert [int(entry) for entry in lattice.signature()] == [int(entry) for entry in stated["signature"]]
        assert int(lattice.determinant()) == int(stated["determinant"])
        assert [
            [int(lattice.b(left, right)) for right in basis] for left in basis
        ] == stated["gram"]

    hyperbolic = catalogued_lattice("0016")
    basis = tuple(hyperbolic.module_generators())
    assert hyperbolic.q(basis[0]) == ZZ(0)
    assert hyperbolic.div(basis[0]) == ZZ(1)
    assert hyperbolic.b(basis[0], basis[1]) == ZZ(1)
