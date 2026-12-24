r"""The Mathieu ``M12`` automorphism group retained from the archive.

The *Atlas of Finite Groups* lists ``|M12| = 95040`` and outer automorphism
multiplicity ``2``.  Since ``M12`` is simple and centerless, conjugation
identifies ``M12`` with its inner automorphism subgroup, so the full
automorphism group has order ``190080`` and the inner subgroup has index two.
"""

import pytest

from sage_extensions.all import *


def test_the_inner_automorphisms_of_the_dihedral_group_of_order_ten_have_index_two() -> None:
    r"""``D_5 = C_5 : C_2`` is centreless and ``Aut(D_5) = C_5 : C_4``: the same index, in a group of order ten."""
    group = Groups.D(5)
    conjugation = group.conjugation_morphism()

    assert group.order() == 10
    assert conjugation.kernel().order() == 1
    assert conjugation.image().order() == 10
    assert group.Aut().order() == 20


@pytest.mark.hard_computation(push_case="test_the_inner_automorphisms_of_the_dihedral_group_of_order_ten_have_index_two")
def test_m12_inner_automorphisms_have_index_two_in_the_full_automorphism_group() -> None:
    group = Groups.Mathieu(12)
    conjugation = group.conjugation_morphism()
    automorphisms = group.Aut()

    assert group.order() == 95040
    assert conjugation.kernel().order() == 1
    assert conjugation.image().order() == 95040
    assert automorphisms.order() == 190080
    assert automorphisms.order() == 2 * conjugation.image().order()
