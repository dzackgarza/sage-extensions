r"""Every public positive Coble plane representative has a distinct integral span (#637).

A complete right-coset section cannot be accepted from its cardinality alone:
the public transports must also give distinct primitive isotropic planes on the
unique ambient orbit.  Any prefix of the direct section exposes a repeated
integral Hermite-normal span inside it.  Every push reads the whole row of
`<2> + U(2) + U(2)`, the shape of `T_Co = <2> + U(2) + E_8(-2)` in rank five, and the
schedule reads the first 200 representatives of `T_Co`.
"""

import pytest

from sage_extensions.all import *


def _spans(row):
    r"""The spans of the planes of `row`, each asserted new when it is met."""
    spans = set()
    for position, cusp in enumerate(row, start=1):
        key = cusp.span()
        assert key not in spans, f"duplicate public plane at position {position}: {key[1]}"
        spans.add(key)
    return spans


def test_the_positive_planes_of_the_rank_five_coble_shape_have_distinct_spans() -> None:
    lattice = NamedLattices.Z_2 + NamedLattices.U_2 + NamedLattices.U_2
    row = lattice.stable_positive_orthogonal_group().cusps(2)
    spans = _spans(iter(row))
    assert sum(True for _ in spans) > 1
    assert cardinal(sum(True for _ in spans)) == row.cardinality()


@pytest.mark.hard_computation(
    push_case="test_the_positive_planes_of_the_rank_five_coble_shape_have_distinct_spans"
)
def test_the_first_two_hundred_positive_coble_planes_have_distinct_spans() -> None:
    row = NamedLattices.Tco.stable_positive_orthogonal_group().cusps(2)
    spans = _spans(cusp for _, cusp in zip(range(200), iter(row)))
    assert sum(True for _ in spans) == 200
