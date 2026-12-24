r"""Public Coble cusp membership respects cusp equality rather than cache state (#637).

A cusp's equality identifies representatives in one real-spinor-positive
 discriminant-kernel orbit even when their exact Hermite spans differ. Ranking
and membership must respect that equality after any span registration is
released. Positive section positions resume at absolute positions, so a cusp
belonging only to the consumed prefix is no longer in the resumed row.
"""

import pytest

from sage_extensions.all import *
from sage_extensions.coble import Coble
from sage_extensions.categories.isotropic_orbits import _arithmetic_cusp, _span_key


@pytest.mark.hard_computation(push_case="test_a_cusp_row_admits_its_orbits.sage::test_the_plane_cusps_of_a_kernel_row_are_distinct_orbits")
def test_equal_cusp_with_another_span_has_the_same_public_index() -> None:
    lattice = NamedLattices.Tco
    subgroup = lattice.stable_positive_orthogonal_group()
    quotient = subgroup.finite_character_quotient()
    row = subgroup.cusps(2)
    selected = row.ranking_map().inverse()(0)
    base = selected.representative()
    generator = next(
        candidate
        for candidate in Coble.kernel_generators(lattice)
        if quotient._real_spinor_norm(candidate).is_one()
        and _span_key(candidate.transport_isotropic_object(base)) != selected.span()
    )
    alternative_plane = generator.transport_isotropic_object(base)
    alternative = _arithmetic_cusp(subgroup, alternative_plane)
    assert alternative.span() != selected.span()
    assert generator.discriminant_morphism().is_one()
    quotient.register_isotropic_transport(alternative_plane, base, generator)
    witness = generator
    assert witness.discriminant_morphism().is_one()
    assert quotient._real_spinor_norm(witness).is_one()
    assert _span_key(witness.transport_isotropic_object(base)) == alternative.span()
    quotient.release_isotropic_lift_of_span(selected.span())
    assert alternative in row
    assert row.ranking_map()(alternative) == 0


def test_released_chosen_span_keeps_membership_and_resume_position() -> None:
    lattice = NamedLattices.Tco
    subgroup = lattice.stable_positive_orthogonal_group()
    quotient = subgroup.finite_character_quotient()
    row = subgroup.cusps(2)
    selected = row.ranking_map().inverse()(0)
    quotient.release_isotropic_lift_of_span(selected.span())
    assert selected in row
    assert row.ranking_map()(selected) == 0
    resumed = subgroup.cusps(2, resume_after=1)
    following = row.ranking_map().inverse()(1)
    assert following in resumed
    assert resumed.ranking_map()(following) == 0
    assert selected not in resumed
