r"""The primitive isotropic line orbits of ``L_d = U ⊕ U ⊕ ⟨−2d⟩``, against the card rows.

A Baily--Borel 0-cusp is a ``Γ``-orbit of primitive isotropic *lines*, so the
number these tests assert is a count of rank-one isotropic sublattices.  Every
expected count is read from the card of the lattice it is about, by tag: the
five cards ``6JRS``, ``6JRT``, ``6JRU``, ``6JRV`` and ``6JRW`` of
``dzackgarza/lattice-database`` are ``L_d`` for ``d = 1, 2, 4, 9, 36``, and each
states its ``O``, ``Õ`` and ``Õ⁺`` rows under ``integral.primitive_orbits``,
whose ``constant`` is the number of orbits of primitive isotropic lines.  No
count here is typed.

The lattice is built from the card's own ``gram_tensor``, and the rank,
signature, determinant and Gram matrix are compared with the card before the
orbit row is read, so the call runs on the card's lattice rather than on one
substituted for it.  These rows are the database's computed ones -- no published
source states these counts -- and ``certifications.integral.primitive_orbits`` is
the stamp they were computed under.
"""

from sage_extensions.all import *  # noqa: F401,F403

import pytest

# The five cards of U ⊕ U ⊕ ⟨−2d⟩, and the subgroups whose line rows they state.
LINE_CARDS = ("6JRS", "6JRT", "6JRU", "6JRV", "6JRW")
LINE_GROUPS = ("O", "Otilde", "Otilde+")
# The O row of every card runs on each push, and all three rows of 6JRS and 6JRT; the kernel rows of
# the larger determinants repeat the same call on a larger double coset.
LINE_ROWS = [
    pytest.param(
        tag,
        group,
        id=f"{tag}-{group}",
        marks=()
        if group == "O" or tag in ("6JRS", "6JRT")
        else pytest.mark.hard_computation(push_case="the same test at 6JRT"),
    )
    for tag in LINE_CARDS
    for group in LINE_GROUPS
]


def stated_orbits(tag):
    r"""The card ``tag``'s primitive-orbit rows, read by tag from the digest."""
    return card("primitive_orbit_series", tag)


def carded_lattice(tag):
    r"""The lattice card ``tag`` states, built from its own Gram tensor."""
    return Lattices(ZZ)(stated_orbits(tag)["gram"])


def acting_group(lattice, group):
    r"""The subgroup of ``O(L)`` that the card's row named ``group`` acts by."""
    if group == "O":
        return lattice.Aut()
    stable = lattice.stable_orthogonal_group()
    if group == "Otilde":
        return stable
    assert group == "Otilde+", group
    return stable.intersection(lattice.O_plus())


@pytest.mark.parametrize("tag,group", LINE_ROWS)
def test_the_line_count_of_a_card_row_is_the_cards_constant_term(tag, group):
    r"""One count, one card row: card ``tag``'s lattice, its ``group``, and the card's ``constant``."""
    stated = stated_orbits(tag)
    lattice = carded_lattice(tag)
    basis = tuple(lattice.module_generators())

    assert sorted(stated["rows"]) == sorted(LINE_GROUPS), tag
    assert int(lattice.module_rank()) == int(stated["rank"]), tag
    assert [int(entry) for entry in lattice.signature()] == [
        int(entry) for entry in stated["signature"]
    ], tag
    assert int(lattice.determinant()) == int(stated["determinant"]), tag
    assert [
        [int(lattice.b(left, right)) for right in basis] for left in basis
    ] == stated["gram"], tag

    orbits = acting_group(lattice, group).isotropic_orbit_representatives(1)
    assert orbits.cardinality() == int(stated["rows"][group]["constant"]), (tag, group)
    for line in orbits:
        vector = line.inclusion()(line.module_generator(0))
        assert vector.q() == ZZ(0), (tag, group)
        assert vector.is_primitive() is True, (tag, group)
