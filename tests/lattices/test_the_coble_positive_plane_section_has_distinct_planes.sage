r"""Every public positive Coble plane representative has a distinct integral span (#637).

A complete right-coset section cannot be accepted from its cardinality alone:
the public transports must also give distinct primitive isotropic planes on the
unique ambient orbit.  The first 200 public representatives suffice to expose
any repeated integral Hermite-normal span in the direct section.
"""

from sage_extensions.all import *


def test_the_first_two_hundred_positive_coble_planes_have_distinct_spans() -> None:
    spans = set()
    subgroup = NamedLattices.Tco.stable_positive_orthogonal_group()
    for position, cusp in enumerate(iter(subgroup.cusps(2)), start=1):
        key = cusp.span()
        assert key not in spans, f"duplicate public plane at position {position}: {key[1]}"
        spans.add(key)
        if position == 200:
            break
    assert sum(True for _ in spans) == 200
