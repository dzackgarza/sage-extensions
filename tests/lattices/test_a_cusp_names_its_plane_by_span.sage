r"""A cusp of a subgroup names its plane by the plane's span, and the row's lifts by the same span.

The cusp row of a kernel of the discriminant character holds one plane an orbit,
and a plane is a constructed parent.  What a cusp keeps is therefore the span of
its representative -- the exact name of the sublattice -- and the plane is built
from that span when a reader asks for it.

A plane row splits the ambient ``O(L)``-orbit of a plane into ``Gamma``-orbits by
the double cosets ``rho(Gamma) \ rho(O(L)) / rho(Stab)``, and registers one
isometry per double coset: the lift ``s_P`` that carries the source plane onto
``P`` (D. Dutour Sikiric and K. Hulek, arXiv:2302.01679v2, Lemma 3.6, printed
p. 22).  A consumer of the row that wants what the lift does to the divided
classes of ``A_L = L^\#/L`` needs ``rho(s_P)``, and the registry keeps that
element beside the lift, read from the split's own evaluation of ``rho``.

The relation between the rows is the incidence of the quotient building, which
``test_the_kernel_incidence_rows.sage`` reads.  Neither kernel row of ``U + U(2)``
holds a lattice-database card (lattice-database#13), so nothing here is a card
value.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403


@pytest.mark.parametrize(
    "positive",
    [
        pytest.param(False, id="Otilde"),
        pytest.param(True, id="Otilde+", marks=pytest.mark.hard_computation(push_case="the same test for Otilde")),
    ],
)
def test_a_cusp_names_its_plane_and_the_lift_its_row_registered_for_it(positive) -> None:
    r"""Two plane cusps of one span each, their lifts, and three line cusps, on \(U \oplus U(2)\).

    **The cusps.**  The discriminant character cuts \(O(L)\) down to a subgroup
    whose plane row splits the one \(O(L)\)-orbit of isotropic planes into two
    orbits and whose line row splits the line orbit into three, so each
    statement is asked of two planes and not of one.  A cusp named by a span
    answers what it names without a transporter search, and the plane it builds
    is the same sublattice.

    **The registry.**  A row registers one lift per plane, keyed by the plane's
    span (:meth:`...OrthogonalCharacterQuotient.register_isotropic_lift`), and a
    cusp keeps that span, so the span-keyed read and the read of the plane
    rebuilt from the span are one datum: the lift, an isometry of the row's
    lattice, and beside it the lift's own discriminant morphism
    \(\rho(s_P)\) -- not an image of it under some other convention.

    **The composite.**  For two planes the composite \(s_2 s_1^{-1}\) acts by
    \(\rho(s_2)\rho(s_1)^{-1}\), which is what a walk carrying one plane's
    classes to another composes, and it carries the first plane onto the second.

    The row is asked fresh: its relation spends a plane's registered lift once
    that plane's edges are decided
    (:meth:`...OrthogonalCharacterQuotient.release_isotropic_lift_of_span`), so
    a row an earlier test has walked no longer answers, while the row itself is
    a cache the subgroup holds.  Clearing it asks the row the same question from
    its own construction, which is the state this contract is about.
    """
    lattice = Lattices(ZZ)("U") + Lattices(ZZ)("U").twist(2)
    subgroup = lattice.stable_orthogonal_group()
    if positive:
        subgroup = subgroup.intersection(lattice.O_plus())
    subgroup.cusps.clear_cache()
    quotient = subgroup.finite_character_quotient()
    line_cusps = subgroup.cusps(1)
    plane_cusps = subgroup.cusps(2)
    assert line_cusps.cardinality() == cardinal(3)
    assert plane_cusps.cardinality() == cardinal(2)

    registered = []
    for cusp in plane_cusps:
        plane = cusp.representative()
        lift, element = quotient.registered_isotropic_lift_of_span(cusp.span())
        assert quotient.registered_isotropic_lift(plane) == (lift, element)
        assert quotient.isotropic_lift_of(plane) == lift
        assert quotient.isotropic_lift_discriminant_of(plane) == element
        assert lift.domain() is lattice
        assert lift.codomain() is lattice
        assert element == lift.discriminant_morphism()
        assert quotient.image(lift)["discriminant"] == element
        registered.append((cusp, lift, element))

    first_cusp, first_lift, first_element = registered[0]
    second_cusp, second_lift, second_element = registered[1]
    move = second_lift * ~first_lift
    assert second_element * ~first_element == move.discriminant_morphism()
    assert move.transport_isotropic_object(first_cusp.representative()) in second_cusp

    for cusp in plane_cusps:
        first = cusp.representative()
        second = cusp.representative()
        assert first.module_rank() == 2
        assert first.is_primitive()
        assert first.is_totally_isotropic()
        assert second.is_primitive()
        assert second.is_totally_isotropic()
        assert first in cusp
        assert second in cusp
    assert first_cusp.span() != second_cusp.span()
    for cusp in line_cusps:
        representative = cusp.representative()
        assert representative.module_rank() == 1
        assert representative.is_totally_isotropic()
