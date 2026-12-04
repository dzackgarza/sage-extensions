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
from sage_extensions.coble import (
    _direct_plane_transport_at,
    _proper_plane_data,
    _raw_direct_plane_transport_at,
)
from sage_extensions.categories.isotropic_orbits import _span_key


def test_the_positive_coble_public_plane_resume_preserves_position() -> None:
    lattice = NamedLattices.Tco
    subgroup = lattice.stable_positive_orthogonal_group()
    quotient = subgroup.finite_character_quotient()
    data = _proper_plane_data(lattice)
    raw, raw_image, _letters = _raw_direct_plane_transport_at(lattice, Integer(1))
    normalized, normalized_image, _letters, flip = _direct_plane_transport_at(
        lattice, Integer(1)
    )
    assert not quotient._real_spinor_norm(raw).is_one()
    assert flip is data["spinor_reverse"]
    assert flip.discriminant_morphism().is_one()
    assert not quotient._real_spinor_norm(flip).is_one()
    assert _span_key(flip.transport_isotropic_object(data["base"])) == _span_key(
        data["base"]
    )
    assert raw_image == normalized_image
    assert _span_key(raw.transport_isotropic_object(data["base"])) == _span_key(
        normalized.transport_isotropic_object(data["base"])
    )
    row = subgroup.cusps(Integer(2))
    assert row.cardinality() == Integer(189720)
    first = row.ranking_map().inverse()(Integer(0))
    second = row.ranking_map().inverse()(Integer(1))
    assert first.span() != second.span()
    assert row.ranking_map()(second) == Integer(1)
    resumed = subgroup.cusps(Integer(2), resume_after=Integer(1))
    assert next(iter(resumed)).span() == second.span()
    late = row.ranking_map().inverse()(Integer(94860))
    assert late.span() != second.span()
    plane = second.representative()
    assert plane.is_primitive() is True
    assert plane.is_totally_isotropic()
    assert plane.module_rank() == Integer(2)
    transport = quotient.isotropic_lift_of(plane)
    assert transport in lattice.O()
    assert not transport.discriminant_morphism().is_one()
    assert quotient._real_spinor_norm(transport).is_one()
    assert transport.domain().gram_tensor().pullback(
        transport
    ) == transport.domain().gram_tensor()
    base = data["base"]
    assert _span_key(transport.transport_isotropic_object(base)) == second.span()
    late_transport = quotient.isotropic_lift_of(late.representative())
    assert quotient.registered_isotropic_discriminant_of_span(
        late.span()
    ) == late_transport.discriminant_morphism()
    classes, finite_order, image_order, class_index = quotient.plane_class_index(plane)
    assert sum(True for _ in classes) == Integer(4)
    assert finite_order == Integer(1981808640)
    assert image_order == Integer(247726080)
    assert class_index == Integer(8)