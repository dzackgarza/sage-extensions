r"""The O⁺ plane row equals the O plane row here, and one odd element proves it (#386).

`Gamma = O^+(L) = ker(sn_R)` is normal of index two in `G = O(L)`.  For a primitive
isotropic plane `P` with `H = Stab_G(P)`, D. Dutour Sikirić and K. Hulek,
arXiv:2302.01679v2, Lemma 3.6, p. 22, identify the `Gamma`-orbits inside `G.P` with
the double cosets `chi(Gamma) \ chi(G) / chi(H)`, and since `[G : Gamma] = 2` that
count is one or two.  It is one as soon as `H` meets `G - Gamma`: one integral
isometry fixing `P` setwise whose real spinor norm is `-1` puts the two halves of
`G.P` in a single `O^+`-orbit.  Such an element is a *proof of one orbit* that needs
nothing else -- no generating family of `H`, no enumeration of `chi(H)`, no
completeness certificate -- and `plane_odd_character_witness` produces one by
solving the plane's block equations (Dutour Sikirić--Hulek, Theorem 4.9, printed
pp. 33--34).

Every plane of the two Enriques lattices carries one, so there the `O^+` plane row is
the ambient `O` plane row and the row the card states is the row the call returns:
`029J` states two `O` plane orbits for `T_En` and the call returns two for `O` and
two for `O^+`, and `T_Co` returns one for each.  The last test is the other side of
the dichotomy: a plane on which no odd element is *exhibited*, whose certified
integral parabolic is even, so the ambient orbit really is two `O^+`-orbits and the
`O^+` row is strictly larger than the `O` row.

What a two-orbit answer needs is the other alternative, supplied where
`exact_isotropic_stabilizer_generators` proves that its family has image all of
`chi(H)`.  A block-form enumeration of the plane's lifts is not that certificate --
an integral stabilizer can be strictly larger than the block matrices
`[[A, E], [0, D]]` of a chosen complement -- and a failed witness search is not the
containment `chi(H) <= chi(O^+)` either.  The marked-lattice fallback is a second,
independent proof of full integral generation: its full lattice-orbit Schreier
family generates `H`, so the plane-orbit operation needs no second parabolic
certificate when that fallback supplies the image.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403

#: The card whose `O` plane row is the degree-two Enriques lattice's own row.
_DEGREE_TWO_ENRIQUES = "029J"

def _odd_stabilizer_witness(lattice, plane):
    r"""One element of `O(L)` fixing ``plane`` setwise with real spinor norm `-1`, or ``None``."""
    return lattice.O_plus().finite_character_quotient().plane_odd_character_witness(plane)


def test_the_degree_two_enriques_plane_row_is_the_card_row() -> None:
    r"""`T_En`: two ambient plane orbits, the card's number, and two under `O^+`.

    The card states the `O` row only, so the `O^+` count is compared with the ambient
    count: the two are equal here because each plane carries an odd stabilizer element
    (`test_every_degree_two_enriques_plane_carries_an_odd_stabilizer_element`), and the
    ambient count is the card's row.
    """
    lattice = NamedLattices.TEn
    under_o = lattice.Aut().isotropic_orbit_representatives(2)
    assert int(under_o.cardinality()) == card_plane_orbit_row(_DEGREE_TWO_ENRIQUES, "O")
    under_o_plus = lattice.O_plus().isotropic_orbit_representatives(2)
    assert int(under_o_plus.cardinality()) == int(under_o.cardinality())


def test_every_degree_two_enriques_plane_carries_an_odd_stabilizer_element() -> None:
    r"""One integral isometry fixing each `T_En` plane, outside `O^+`.

    The three checks are the hypotheses of the one-orbit argument: an integral isometry
    of the lattice, a setwise stabilizer of the plane, and an element outside `O^+`.
    The last is membership in `O^+` itself, not a determinant or a spinor norm read
    separately, because the witnesses here are of determinant `+1`.
    """
    lattice = NamedLattices.TEn
    automorphisms = lattice.Aut()
    for plane in automorphisms.isotropic_orbit_representatives(2):
        witness = _odd_stabilizer_witness(lattice, plane)
        assert witness in automorphisms
        assert plane.stabilizes(witness) is True
        assert witness not in lattice.O_plus()


def test_the_contractible_enriques_plane_row_under_o_plus_is_its_ambient_row() -> None:
    r"""`T_Co`: one ambient plane orbit, an odd stabilizer element, one `O^+` orbit."""
    lattice = NamedLattices.Tco
    automorphisms = lattice.Aut()
    planes = automorphisms.isotropic_orbit_representatives(2)
    assert int(planes.cardinality()) == 1
    for plane in planes:
        witness = _odd_stabilizer_witness(lattice, plane)
        assert witness in automorphisms
        assert plane.stabilizes(witness) is True
        assert witness not in lattice.O_plus()
    assert int(lattice.O_plus().isotropic_orbit_representatives(2).cardinality()) == 1


@pytest.mark.parametrize(
    "lattice",
    [
        pytest.param(
            Lattices(ZZ)("U") + Lattices(ZZ)("U") + Lattices(ZZ)([[-2]]), id="U+U+<-2>"
        ),
        pytest.param(NamedLattices.Tco, id="Tco", marks=pytest.mark.hard_computation(push_case="the same test at U+U+<-2>")),
        pytest.param(NamedLattices.TEn, id="TEn", marks=pytest.mark.hard_computation(push_case="the same test at U+U+<-2>")),
    ],
)
def test_the_parabolic_certificate_is_available_on_every_plane_here(lattice) -> None:
    r"""The certificate the two-orbit answer would need is present on these planes.

    `parabolic_completeness_decision` is one way
    `exact_isotropic_stabilizer_generators` certifies the image needed for two
    orbits; on a maximal isotropic plane of a signature `(2, n)` lattice the
    quotient `P^perp / P` is negative definite, so the block construction is
    certified complete.  Where that construction does not apply, the exact
    operation's marked-lattice Schreier construction supplies the full integral
    family instead.
    """
    planes = tuple(lattice.Aut().isotropic_orbit_representatives(2))
    assert planes
    for plane in planes:
        certified, obstruction = plane.parabolic_completeness_decision()
        assert certified is True
        assert obstruction is None


#: The one lattice found where the plane's stabilizer is even: a blind search over a
#: certified parabolic family that lies inside `O^+`.
_BLIND_WITNESS = [[0, 0, 3, 0], [0, 0, 0, 9], [3, 0, -6, -5], [0, 9, -5, -6]]


def test_a_plane_with_no_exhibited_odd_element_is_two_o_plus_orbits() -> None:
    r"""The split specimen: a blind witness search over an even certified parabolic.

    `plane_odd_character_witness` returns `None` on the plane `P = <e1, e2>`, because
    none of the seven plane actions lifts there -- `diag(1, -1)` on `P` among them --
    and the chosen complement `W = <w1, w2>` has `|det B| = 27`, so `P + W` is a proper
    sublattice of `L` and the integral stabilizer is larger than the block matrices of
    that complement.  A failed search is not the containment, so the answer comes from
    the parabolic family, which `parabolic_completeness_decision` certifies to be all
    of `H`; every one of its generators lies in `O^+`, and a subgroup generated by
    elements of `O^+` lies in `O^+`.  So `chi(H) <= chi(O^+)` and, by Lemma 3.6, this
    ambient `O(L)`-orbit is **two** `O^+`-orbits -- the one specimen in this file whose
    `O^+` plane row is larger than its `O` plane row.

    The count itself is asserted by
    `test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits`: the public call
    asks for the ambient character image order here, which needs generators of `O(L)`.
    What this test pins is the containment the answer rests on, on the certified family
    the call is required to use.
    """
    lattice = Lattices(ZZ)(_BLIND_WITNESS)
    labels = tuple(lattice.module_generating_set())
    plane = lattice.primitive_isotropic_subobject(
        lattice.module_generator(labels[0]), lattice.module_generator(labels[1])
    )
    assert _odd_stabilizer_witness(lattice, plane) is None
    certified, obstruction = plane.parabolic_completeness_decision()
    assert certified is True
    assert obstruction is None
    family = plane.parabolic_stabilizer_generators()
    assert len(family) > 0
    outside = [generator for generator in family if generator not in lattice.O_plus()]
    assert outside == []


def test_the_blind_lattice_has_another_ambient_plane_orbit() -> None:
    lattice = Lattices(ZZ)(_BLIND_WITNESS)
    e0, e1, e2, e3 = tuple(lattice.module_generators())
    named_plane = lattice.primitive_isotropic_subobject(e0, e1)
    other_vectors = (e0 + 2 * e1, 9 * e1 - 6 * e2 + e3)
    other_plane = lattice.primitive_isotropic_subobject(*other_vectors)
    assert all(vector.q() == lattice.base_ring().zero() for vector in other_vectors)
    assert lattice.b(*other_vectors) == lattice.base_ring().zero()
    assert other_plane.is_primitive() is True
    automorphisms = lattice.Aut()
    assert automorphisms.isotropic_equivalence_witness(named_plane, other_plane) is None
    assert automorphisms.isotropic_equivalence_witness(other_plane, named_plane) is None


@pytest.mark.hard_computation(push_case="test_a_plane_with_no_exhibited_odd_element_is_two_o_plus_orbits")
def test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits() -> None:
    r"""The blind plane's ambient `O(L)`-orbit is two `O^+`-orbits, from the public call.

    `H = Stab_{O(L)}(P)` has its certified integral parabolic `S` of 15 generators,
    and every one of them lies in `O^+(L)`, so `chi(H) <= chi(O^+)` and Dutour
    Sikirić--Hulek, Lemma 3.6, printed p. 22, gives exactly two `O^+`-orbits inside
    `O(L).P`.  The public plane-orbit operation is asked for the orbits inside that
    one ambient orbit, which is the argument it takes; both are returned as planes
    of `L`, both `O(L)`-equivalent to `P`, and they are not `O^+`-equivalent to each
    other, which is what two orbits means.
    """
    lattice = Lattices(ZZ)(_BLIND_WITNESS)
    labels = tuple(lattice.module_generating_set())
    plane = lattice.primitive_isotropic_subobject(
        lattice.module_generator(labels[0]), lattice.module_generator(labels[1])
    )
    group = lattice.O_plus()
    certified, obstruction = plane.parabolic_completeness_decision()
    assert certified is True
    assert obstruction is None
    family = plane.parabolic_stabilizer_generators()
    assert len(family) == 15
    assert [generator for generator in family if generator not in group] == []
    orbits = group.isotropic_plane_orbits([plane])
    assert int(orbits.cardinality()) == 2
    representatives = [orbit.representative() for orbit in orbits]
    automorphisms = lattice.Aut()
    for representative in representatives:
        assert representative.is_primitive() is True
        assert all(vector.q() == lattice.base_ring().zero() for vector in representative.inclusion().domain().module_generators())
        assert automorphisms.isotropic_equivalence_witness(plane, representative) is not None
    assert group.isotropic_equivalence_witness(representatives[0], representatives[1]) is None


def test_an_odd_element_makes_the_second_blind_plane_one_o_plus_orbit() -> None:
    r"""`Q = <e1 + 2 e2, 9 e1 - 6 e2 + e3>`: one odd stabilizer element, one orbit.

    The element is an isometry of the lattice, fixes `Q` setwise and lies outside
    `O^+`, so the public call answers one orbit by Lemma 3.6 without a generating
    family of `O(L)`.
    """
    lattice = Lattices(ZZ)(_BLIND_WITNESS)
    basis = tuple(lattice.module_generators())
    plane = lattice.primitive_isotropic_subobject(
        basis[0] + 2 * basis[1], 9 * basis[1] - 6 * basis[2] + basis[3]
    )
    group = lattice.O_plus()
    witness = _odd_stabilizer_witness(lattice, plane)
    assert witness in lattice.Aut()
    assert plane.stabilizes(witness) is True
    assert witness not in group
    assert int(group.isotropic_plane_orbits([plane]).cardinality()) == 1


@pytest.mark.hard_computation(push_case="test_an_odd_element_makes_the_second_blind_plane_one_o_plus_orbit")
def test_the_second_ambient_plane_class_is_a_single_o_plus_orbit() -> None:
    r"""The companion plane `Q` is one `O^+`-orbit, decided by an exhibited odd element.

    `Q = <e1 + 2 e2, 9 e1 - 6 e2 + e3>` is primitive and totally isotropic and is not
    `O(L)`-equivalent to `P = <e1, e2>`
    (`test_the_blind_lattice_has_another_ambient_plane_orbit`), so the answer for `P`
    does not name the count of the lattice's plane row.  Unlike `P`, the stabilizer of
    `Q` meets the odd coset: its certified integral parabolic family contains an
    element of real spinor norm `-1`, and so does the marked-lattice stabilizer family.
    That element has determinant `1`, which is why its parity is read as membership in
    `O^+ = ker(sn_RR)` and never from a determinant.  An element of `H` outside `O^+`
    gives `chi(O^+) chi(H) = chi(O(L))`, so by D. Dutour Sikirić and K. Hulek,
    arXiv:2302.01679v2, Lemma 3.6, printed p. 22, the double cosets of `O(L).Q` are
    one and the public call returns one plane, not two.

    The lattice therefore carries both answers: `P` is two `O^+`-orbits and `Q` is one,
    and neither count is read from a failed witness search.
    """
    lattice = Lattices(ZZ)(_BLIND_WITNESS)
    zero = lattice.base_ring().zero()
    basis = tuple(lattice.module_generators())
    vectors = (basis[0] + 2 * basis[1], 9 * basis[1] - 6 * basis[2] + basis[3])
    plane = lattice.primitive_isotropic_subobject(*vectors)
    assert all(vector.q() == zero for vector in vectors)
    assert lattice.b(vectors[0], vectors[1]) == zero
    assert plane.is_primitive() is True
    assert int(plane.module_rank()) == 2
    certified, obstruction = plane.parabolic_completeness_decision()
    assert certified is True
    assert obstruction is None
    group = lattice.O_plus()
    automorphisms = lattice.Aut()
    quotient = group.finite_character_quotient()
    witness = quotient.plane_odd_character_witness(plane)
    assert witness in automorphisms
    assert plane.stabilizes(witness) is True
    assert witness.determinant() == ZZ.one()
    assert witness not in group
    marked = tuple(automorphisms.isotropic_stabilizer_generators(plane))
    assert all(generator in automorphisms for generator in marked)
    assert all(plane.stabilizes(generator) is True for generator in marked)
    outside = tuple(generator for generator in marked if generator not in group)
    assert outside
    assert all(generator.determinant() == ZZ.one() for generator in outside)
    parabolic = tuple(plane.parabolic_stabilizer_generators())
    assert all(generator in automorphisms for generator in parabolic)
    assert all(plane.stabilizes(generator) is True for generator in parabolic)
    assert any(generator not in group for generator in parabolic)
    exact = tuple(quotient.exact_isotropic_stabilizer_generators(plane))
    assert int(quotient.splitting_isometries(exact).cardinality()) == 1
    assert int(quotient.splitting_isometries(marked).cardinality()) == 1
    orbits = group.isotropic_plane_orbits([plane])
    assert int(orbits.cardinality()) == 1
    representative = next(iter(orbits)).representative()
    assert representative.is_primitive() is True
    assert automorphisms.isotropic_equivalence_witness(plane, representative) in automorphisms


@pytest.mark.hard_computation(push_case="test_an_odd_element_makes_the_second_blind_plane_one_o_plus_orbit")
def test_the_two_plane_classes_of_the_blind_lattice_are_three_o_plus_orbits() -> None:
    r"""The public plane row over both known ambient classes: `2 + 1 = 3` orbits.

    The call classifies the `O^+(L)`-orbits inside each `O(L)`-orbit it is given, so
    the two classes of the blind lattice contribute the two certified-split planes
    over `P = <e1, e2>` and the single plane over
    `Q = <e1 + 2 e2, 9 e1 - 6 e2 + e3>` whose stabilizer meets the odd coset.  The
    count is the sum of the two double-coset counts and not a consequence of the
    ambient classes being distinct.
    """
    lattice = Lattices(ZZ)(_BLIND_WITNESS)
    basis = tuple(lattice.module_generators())
    named = lattice.primitive_isotropic_subobject(basis[0], basis[1])
    other = lattice.primitive_isotropic_subobject(
        basis[0] + 2 * basis[1],
        9 * basis[1] - 6 * basis[2] + basis[3],
    )
    group = lattice.O_plus()
    automorphisms = lattice.Aut()
    orbits = group.isotropic_plane_orbits([named, other])
    assert int(orbits.cardinality()) == 3
    representatives = tuple(orbit.representative() for orbit in orbits)
    assert all(representative.is_primitive() is True for representative in representatives)
    over_named = sum(
        1
        for representative in representatives
        if automorphisms.isotropic_equivalence_witness(named, representative) is not None
    )
    over_other = sum(
        1
        for representative in representatives
        if automorphisms.isotropic_equivalence_witness(other, representative) is not None
    )
    assert (over_named, over_other) == (2, 1)


def test_the_exact_plane_stabilizer_family_survives_an_indefinite_quotient() -> None:
    r"""The exact stabilizer family of a plane whose quotient is indefinite.

    `L = U + U + U` has signature `(3,3)` and the plane `P = <e1,e2>` of its first
    hyperbolic plane is primitive and totally isotropic but not maximal, so
    `P^perp / P = U` is indefinite and the block equations of Dutour Sikirić--Hulek,
    Theorem 4.9, printed pp. 33--34, have no completeness certificate here:
    `parabolic_completeness_decision` returns `False` with that obstruction, not a
    family that fails to generate.  The operation that owns the exact integral
    stabilizer image must then fall back to the marked-lattice stabilizer
    construction, which is the full setwise stabilizer `H` -- not call the plane's
    parabolic, whose construction asserts on an indefinite quotient.

    The family is what a containment proof reads: if every one of its elements lies
    in `O^+(L)` then `chi(H) <= chi(O^+)`, and by Dutour Sikirić--Hulek, Lemma 3.6,
    printed p. 22, the ambient orbit is two `O^+`-orbits.
    """
    gram = [[0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0]]
    lattice = Lattices(ZZ)(gram)
    labels = tuple(lattice.module_generating_set())
    first, second = lattice.module_generator(labels[0]), lattice.module_generator(labels[2])
    assert first.q() == lattice.base_ring().zero()
    assert second.q() == lattice.base_ring().zero()
    assert lattice.b(first, second) == lattice.base_ring().zero()
    plane = lattice.primitive_isotropic_subobject(first, second)
    assert plane.is_primitive() is True
    certified, obstruction = plane.parabolic_completeness_decision()
    assert certified is False
    assert obstruction is not None
    automorphisms = lattice.Aut()
    family = lattice.O_plus().finite_character_quotient().exact_isotropic_stabilizer_generators(plane)
    assert len(family) > 0
    for generator in family:
        assert generator in automorphisms
        assert plane.stabilizes(generator) is True


def test_the_marked_stabilizer_family_decides_a_plane_without_a_parabolic_certificate() -> None:
    r"""Containment decided on a plane whose parabolic has no certificate.

    On `L = U + U + U` and `P = <e1,e2>` the parabolic certifies nothing
    (`P^perp / P = U` is indefinite), and the exact stabilizer family is the
    marked-lattice stabilizer construction's ten generators.  Four of them lie
    outside `O^+(L)` -- an exhibited odd element of the full integral stabilizer,
    not a determinant read separately -- so `chi(H)` is not contained in
    `chi(O^+)` and the double cosets `chi(O^+) \ chi(O(L)) / chi(H)` of Dutour
    Sikirić--Hulek, Lemma 3.6, printed p. 22, are one: the ambient orbit is a
    single `O^+`-orbit.  The split count is read from the same family, so the
    one-class answer is computed and not inferred from a missing witness.
    """
    gram = [[0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0]]
    lattice = Lattices(ZZ)(gram)
    labels = tuple(lattice.module_generating_set())
    plane = lattice.primitive_isotropic_subobject(
        lattice.module_generator(labels[0]), lattice.module_generator(labels[2])
    )
    group = lattice.O_plus()
    quotient = group.finite_character_quotient()
    family = quotient.exact_isotropic_stabilizer_generators(plane)
    marked = tuple(lattice.Aut().isotropic_stabilizer_generators(plane))
    assert len(family) == len(marked) == 10
    assert family == marked
    outside = [generator for generator in family if generator not in group]
    assert len(outside) == 4
    assert all(plane.stabilizes(generator) is True for generator in outside)
    assert len(quotient.splitting_isometries(family)) == 1
    assert int(group.isotropic_plane_orbits([plane]).cardinality()) == 1
