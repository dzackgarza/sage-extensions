r"""Resuming the positive Coble plane row preserves its public representatives (#637).

The positive plane row has a direct right-coset section.  A resumable public
iterator must continue at the representative after the consumed prefix rather
than returning the prefix again.  Compare equal spans through the public
``Otilde^+(T_Co).cusps(2)`` operation.  The global-base section lifts live in
``O^+(T_Co)`` and their nontrivial discriminant actions separate double cosets;
their retained images must equal the exact integral actions.  Membership in
``Otilde^+(T_Co)`` instead governs relative transporters ``b a^(-1)`` within one
cusp, not each global-base lift.
"""

from sage_extensions.all import *


def test_the_positive_coble_public_plane_resume_preserves_position() -> None:
    lattice = NamedLattices.Tco
    subgroup = lattice.stable_positive_orthogonal_group()
    row = subgroup.cusps(2)
    assert row.cardinality() == 189720
    first = row.ranking_map().inverse()(0)
    second = row.ranking_map().inverse()(1)
    assert first.span() != second.span()
    assert row.ranking_map()(second) == 1
    resumed = subgroup.cusps(2, resume_after=1)
    assert next(iter(resumed)).span() == second.span()
    late = row.ranking_map().inverse()(94860)
    assert late.span() != second.span()
    plane = second.representative()
    assert plane.is_primitive() is True
    assert plane.is_totally_isotropic()
    assert plane.module_rank() == 2
    quotient = subgroup.finite_character_quotient()
    transport = quotient.isotropic_lift_of(plane)
    assert transport in lattice.O()
    assert not transport.discriminant_morphism().is_one()
    assert quotient._real_spinor_norm(transport).is_one()
    assert transport.domain().gram_tensor().pullback(transport) == transport.domain().gram_tensor()
    base = next(iter(lattice.O().isotropic_orbit_representatives(2)))
    assert transport.transport_isotropic_object(base) == plane
    late_transport = quotient.isotropic_lift_of(late.representative())
    assert quotient.registered_isotropic_discriminant_of_span(late.span()) == late_transport.discriminant_morphism()
    classes, finite_order, image_order, class_index = quotient.plane_class_index(plane)
    assert sum(True for _ in classes) == 4
    assert finite_order == 1981808640
    assert image_order == 247726080
    assert class_index == 8
