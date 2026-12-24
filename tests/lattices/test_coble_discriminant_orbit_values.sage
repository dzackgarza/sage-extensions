r"""The Coble discriminant form's orbits are exactly its quadratic-value fibres.

``B = <1> + U + E8(-1)`` has signature ``(2, 9)``; ``T = B.twist(2)`` is the
Coble discriminant form's source and ``D = T.discriminant_quadratic_form()`` has
order ``2^11 = 2048``.  Its quadratic form takes four values in
``QQ/2ZZ`` --- ``0``, ``1/2``, ``1`` and ``3/2`` --- and the ``q = 0`` fibre is
the isotropic set, of which the research consumer independently counts 528
elements.

``O(D)`` acts on ``D`` and ``D.orbits()`` returns six orbits, of sizes
``527, 527, 496, 496, 1, 1``.  The sizes alone do not say which orbit is
isotropic: the two 527s are *not* both isotropic, because the ``q = 0`` fibre
has 528 elements in total and only one orbit can be its nonzero part.  What
separates them is the quadratic value: the ``q = 0`` fibre is the singleton
``{0}`` together with the one 527 orbit, and the other 527 orbit belongs to the
``q = 1/2`` fibre, which has 527 + 1 = 528 elements as well.  So the value
partition of ``D`` is ``528, 528, 496, 496`` over ``0, 1/2, 1, 3/2``.

That is what this file checks: every orbit is constant on ``q``, the orbits
partition ``D``, each value fibre is the union of the orbits carrying its value,
and the ``q = 0`` fibre is exactly ``D.isotropic_elements()``.  The form of order 32
from ``<1> + U + U`` has the same six orbits and the same four values, so it decides
the claim on a push; the Coble form itself runs on the schedule.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403


def _check_orbits_are_value_fibres(base, nonzero_isotropic, other) -> None:
    r"""``O(D)``'s six orbits split ``D`` by ``q``, not by size.

    ``base`` is odd unimodular of signature ``(p, q)`` with ``p - q = 1 mod 8`` and rank ``2k + 1``,
    so ``D`` has order ``2^(2k+1)``; ``nonzero_isotropic = 2^(2k-1) + 2^(k-1) - 1`` and
    ``other = 2^(2k-1) - 2^(k-1)``.
    """
    form = base.twist(2).discriminant_quadratic_form()
    zero = form.zero()
    isotropic = form.isotropic_elements()
    elements = tuple(form.elements())

    order = 2 * (nonzero_isotropic + 1 + other)
    assert form.cardinality() == order
    assert isotropic.cardinality() == nonzero_isotropic + 1
    assert form.q(zero) == form.value_module().zero()

    orbits = tuple(form.orbits())
    assert sorted(len(orbit) for orbit in orbits) == [1, 1, other, other, nonzero_isotropic, nonzero_isotropic]

    # Every orbit is a single quadratic-value class.
    orbit_sizes_by_value = {}
    orbit_members = []
    for orbit in orbits:
        points = tuple(orbit)
        values = [form.q(point) for point in points]
        value = values[0]
        assert all(one == value for one in values), (
            f"the orbit of size {len(points)} mixes quadratic values"
        )
        orbit_sizes_by_value.setdefault(value, []).append(len(points))
        orbit_members.append((value, points))

    # The orbits partition the module: no point repeats and every point occurs.
    seen = {}
    for value, points in orbit_members:
        for point in points:
            assert point not in seen, f"{point} lies in two orbits"
            seen[point] = value
    assert len(seen) == order
    assert all(point in seen for point in elements)

    # Each value fibre, read off the form itself, is the union of the orbits
    # carrying that value.
    fibre_sizes = {}
    for point in elements:
        value = form.q(point)
        fibre_sizes[value] = fibre_sizes.get(value, 0) + 1
    assert sum(fibre_sizes.values()) == order
    for value, sizes in orbit_sizes_by_value.items():
        assert sum(sizes) == fibre_sizes[value], (
            f"the orbits of quadratic value {value} have {sum(sizes)} points, "
            f"but the fibre has {fibre_sizes[value]}"
        )

    # The isotropic set is exactly the q = 0 fibre, checked point by point, and
    # the singleton {0} is one of its orbits, so only one of the two
    # largest orbits is isotropic.
    zero_value = form.q(zero)
    assert fibre_sizes[zero_value] == nonzero_isotropic + 1
    for point in elements:
        assert (point in isotropic) == (form.q(point) == zero_value), (
            f"the isotropic set and the q = {zero_value} fibre differ at {point}"
        )
    assert sorted(len(points) for value, points in orbit_members if value == zero_value) == [1, nonzero_isotropic]
    assert sorted(len(points) for value, points in orbit_members if value != zero_value) == [1, other, other, nonzero_isotropic]

    # The second orbit of that size is the nonzero part of a fibre that is not isotropic.
    assert sorted(fibre_sizes.values()) == [other, other, nonzero_isotropic + 1, nonzero_isotropic + 1]


def test_the_orbits_of_a_form_of_order_thirty_two_are_its_quadratic_value_fibres() -> None:
    r"""``B = <1> + U + U``: ``D`` has order ``2^5`` and orbits of sizes ``9, 9, 6, 6, 1, 1``."""
    _check_orbits_are_value_fibres(Lattices(ZZ)([[1]]) + Lattices(ZZ)("U") + Lattices(ZZ)("U"), 9, 6)


@pytest.mark.hard_computation(push_case="test_the_orbits_of_a_form_of_order_thirty_two_are_its_quadratic_value_fibres")
def test_the_coble_discriminant_orbits_are_its_quadratic_value_fibres() -> None:
    r"""The Coble form: orbits of sizes ``527, 527, 496, 496, 1, 1``."""
    _check_orbits_are_value_fibres(
        Lattices(ZZ)([[1]]) + Lattices(ZZ)("U") + Lattices(ZZ)("E8").twist(-1), 527, 496
    )
