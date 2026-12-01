r"""Resuming the positive Coble plane row preserves its public representatives (#637).

The positive plane row has a direct right-coset section.  A resumable public
iterator must continue at the representative after the consumed prefix rather
than returning the prefix again.  Compare equal spans through the public
``Otilde^+(T_Co).cusps(2)`` operation.
"""

from sage_extensions.all import *


def test_the_positive_coble_public_plane_resume_preserves_position() -> None:
    subgroup = NamedLattices.Tco.stable_positive_orthogonal_group()
    rows = iter(subgroup.cusps(2))
    first = next(rows).span()
    second = next(rows).span()
    assert first != second
    resumed = iter(subgroup.cusps(2, resume_after=1))
    assert next(resumed).span() == second
