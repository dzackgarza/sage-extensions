r"""Archive reconciliation for coeven and coodd integral lattices."""

import pytest

from sage_extensions.all import *


def test_coevenness_is_the_integrality_of_the_full_discriminant_quadratic_form() -> None:
    assert NamedLattices.U.is_coeven()
    assert NamedLattices.E8.is_coeven()
    assert NamedLattices.U_2.is_coeven()

    assert not NamedLattices.A2.is_coeven()
    assert NamedLattices.A2.is_coodd()


def _assert_delta_is_the_coeven_condition(lattice) -> None:
    delta = EvenTwoElementaryLattices(ZZ)(lattice).delta()
    assert lattice.is_coeven() == (delta == 0)
    assert lattice.is_coodd() == (delta == 1)


def test_two_elementary_delta_is_the_specialized_coeven_condition() -> None:
    r"""Both values of ``delta``: zero on ``U`` and ``U(2)``, one on ``A_1``."""
    assert EvenTwoElementaryLattices(ZZ)(NamedLattices.U_2).delta() == 0
    assert EvenTwoElementaryLattices(ZZ)(Lattices(ZZ)("A1")).delta() == 1
    for lattice in (NamedLattices.U, NamedLattices.U_2, Lattices(ZZ)("A1")):
        _assert_delta_is_the_coeven_condition(lattice)


@pytest.mark.hard_computation(push_case="test_two_elementary_delta_is_the_specialized_coeven_condition")
def test_two_elementary_delta_is_the_specialized_coeven_condition_on_the_named_lattices() -> None:
    for lattice in (
        NamedLattices.E8,
        NamedLattices.E8_2,
        NamedLattices.E10_2,
        NamedLattices.TEn,
    ):
        _assert_delta_is_the_coeven_condition(lattice)
