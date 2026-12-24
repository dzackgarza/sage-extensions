r"""Ambient-centralizer lifts of the Enriques anti-invariant cusp action."""

import pytest

from sage_extensions.all import *


def _swap():
    r"""The exchange of the two planes of `U + U`; its anti-invariant lattice is `U(2)`."""
    lattice = NamedLattices.U + NamedLattices.U
    first, second, third, fourth = lattice.module_generators()
    labels = tuple(lattice.module_generating_set())
    return lattice.O()(dict(zip(labels, (third, fourth, first, second), strict=True)))


def test_minus_identity_on_the_anti_invariant_lattice_of_a_swap_lifts_to_its_centralizer() -> None:
    r"""`-id` on `U(2) = {(x, -x)}` extends to `U + U` and commutes with the exchange.

    `U + U` is an overlattice of index four of the two eigenlattices `U(2) + U(2)`, so
    the extension has a glue to respect: `-id` acts trivially on the two-elementary
    discriminant group, and its lift is neither the identity nor the exchange's inverse image
    of a trivial restriction.
    """
    swap = _swap()
    extension = swap.primitive_extension()
    anti = extension.orthogonal_complement
    minus_identity = anti.O()(
        {
            label: -anti.module_generator(label)
            for label in anti.module_generating_set()
        }
    )

    assert anti.is_isometric(NamedLattices.U_2)
    assert minus_identity in extension.coinvariant_extension_subgroup()
    lifted = extension.lift_coinvariant_extension_element(minus_identity)

    assert lifted in extension.centralizer_group()
    assert lifted != swap.domain().O().one()
    assert extension.coinvariant_restriction(lifted) == minus_identity
    assert lifted * swap == swap * lifted


@pytest.mark.hard_computation(push_case="test_minus_identity_on_the_anti_invariant_lattice_of_a_swap_lifts_to_its_centralizer")
def test_minus_identity_on_the_anti_invariant_lattice_lifts_to_the_k3_centralizer() -> None:
    extension = Involutions.I_En.primitive_extension()
    anti = extension.orthogonal_complement
    anti_group = extension.coinvariant_extension_subgroup()
    minus_identity = anti.O()(
        {
            label: -anti.module_generator(label)
            for label in anti.module_generating_set()
        }
    )

    assert anti.is_isometric(NamedLattices.TEn)
    assert minus_identity in anti_group
    lifted = extension.lift_coinvariant_extension_element(minus_identity)

    assert lifted in extension.centralizer_group()
    assert extension.coinvariant_restriction(lifted) == minus_identity
    assert lifted * Involutions.I_En == Involutions.I_En * lifted


