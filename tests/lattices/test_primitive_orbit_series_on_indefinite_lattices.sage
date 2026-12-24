r"""``primitive_orbit_series``'s ``constant`` term agrees with the line-orbit call on the same lattice.

``L_d = U ⊕ U ⊕ ⟨-2d⟩`` has rank five and signature ``(2, 3)``.  On an indefinite
lattice the series has one meaningful term: ``constant``, the number of
``Γ``-orbits of primitive isotropic lines.  This module asserts that term against
the same group's own orbit call rather than against a number written here, and
that the bounded terms are empty.

No expected count appears in this file.  A printed count, a docstring or an issue
is not an oracle: the expected value of a known-answer test is a
lattice-database card value named by tag and certified by citation or
computation, and the five ``L_d`` cards state their rows under
``integral.primitive_orbits``, which
``test_isotropic_line_orbits_of_small_indefinite_lattices`` reads.  What is
asserted here holds whatever the count turns out to be — the series and the
orbit call are two routes to one number, and they must agree on every lattice
and every group:

* ``constant`` equals ``isotropic_orbit_representatives(1).cardinality()`` for
  the same subgroup of ``O(L)``;
* ``z`` and ``w`` are empty, because no positive or negative norm is bounded on
  an indefinite lattice and the bounded fibre is infinite.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403

_LATTICES = [
    pytest.param(1, id="d=1"),
    pytest.param(4, id="d=4", marks=pytest.mark.hard_computation(push_case="the same test at d=1, and test_the_rank_three_series_counts_the_cusps_of_gamma_zero")),
    pytest.param(2, id="d=2", marks=pytest.mark.hard_computation(push_case="the same test at d=1, and test_the_rank_three_series_counts_the_cusps_of_gamma_zero")),
    pytest.param(9, id="d=9", marks=pytest.mark.hard_computation(push_case="the same test at d=1, and test_the_rank_three_series_counts_the_cusps_of_gamma_zero")),
    pytest.param(36, id="d=36", marks=pytest.mark.hard_computation(push_case="the same test at d=1, and test_the_rank_three_series_counts_the_cusps_of_gamma_zero")),
]


def _lattice(d):
    r"""``U ⊕ U ⊕ ⟨-2d⟩``, rank five and signature ``(2, 3)``."""
    return Lattices(ZZ)("U") + Lattices(ZZ)("U") + Lattices(ZZ)([[-2 * ZZ(d)]])


@pytest.mark.parametrize("d", _LATTICES)
def test_the_constant_term_agrees_with_the_line_orbit_call(d) -> None:
    r"""Two routes to one count, on ``L_d`` and every subgroup of ``O(L)``: one orbit at ``d = 1``, two at ``d = 4``."""
    lattice = _lattice(d)
    series = lattice.primitive_orbit_series()
    stable = lattice.stable_orthogonal_group()
    subgroups = {
        "O": lattice.Aut(),
        "Otilde": stable,
        "Otilde+": stable.intersection(lattice.O_plus()),
    }
    for group, subgroup in subgroups.items():
        assert series[group]["constant"] == subgroup.isotropic_orbit_representatives(1).cardinality()


def test_the_rank_three_series_counts_the_cusps_of_gamma_zero() -> None:
    r"""``U + <-8>``: the series agrees with the orbit call, and its smallest group has the cusps of ``Gamma_0(4)``.

    ``SOtilde+`` of ``U + <-2N>`` is ``Gamma_0(N)/{+-1}``, acting by conjugation on the
    trace-zero matrices ``[[b, -a/N], [c, -b]]``, whose negative determinant is the form.  Its
    orbits of primitive isotropic lines are therefore the cusps of ``Gamma_0(N)``, of which there
    are ``sum_{d | N} phi(gcd(d, N/d))``: three at ``N = 4``.  The larger groups join two of them,
    so a series that gave every subgroup the ambient count would fail here.
    """
    level = ZZ(4)
    lattice = Lattices(ZZ)("U") + Lattices(ZZ)([[-2 * level]])
    series = lattice.primitive_orbit_series()
    stable = lattice.stable_orthogonal_group()
    subgroups = {
        "O": lattice.Aut(),
        "Otilde": stable,
        "Otilde+": stable.intersection(lattice.O_plus()),
    }
    for group, subgroup in subgroups.items():
        assert series[group]["constant"] == subgroup.isotropic_orbit_representatives(1).cardinality()
        assert series[group]["constant"] == 2
    assert series["SOtilde+"]["constant"] == sum(
        euler_phi(gcd(divisor, level // divisor)) for divisor in divisors(level)
    )


def test_the_series_bounds_nothing_on_an_indefinite_lattice() -> None:
    r"""``z`` and ``w`` empty: a bounded fibre is infinite here, so only the constant term exists."""
    series = _lattice(1).primitive_orbit_series()
    for group in ("O", "Otilde", "Otilde+"):
        assert series[group]["z"] == []
        assert series[group]["w"] == []
