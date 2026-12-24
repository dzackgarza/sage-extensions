r"""The kernel incidence rows of ``T_Co`` on the lattices the per-test gate can afford (#381).

``Otilde(T_Co) = ker rho`` and ``Otilde+(T_Co) = ker(rho, sn_RR)`` are the two
kernel groups whose plane rows #390 returns, 189720 planes each, and #381 owes
their incidence with the line rows of #357.  The rows themselves are the CI job
``tests/coble_gamma_co_2_incidence_rows.py --rows Otilde,Otilde+ --lattice Tco``:
each realizes one plane per double coset, so they are dispatched, never
repeated in this gate.  This file gates, on the lattices whose rows the gate
can afford, what the construction guarantees for **every** output of a kernel
incidence row, and the two counts that are forced.

**The guarantees.**  The edge set of the incidence at a subgroup ``Gamma`` is
the set of ``(Stab_Gamma(P), line)`` orbit pairs, one per ``Gamma``-orbit of
flags whose line lies in its plane, read as pairs of cusps; so for every
output of ``tits_building_incidence()``:

* each edge joins a line that lies in its plane -- the edge's line term is in
  its plane term, and one element of ``Gamma`` carries the selected line cusp
  representative into the selected plane cusp representative;
* the edges are a relation: no two of them share their line and plane cusp
  endpoints, and each edge's two cusps are cusps of the row;
* every line cusp and every plane cusp is a vertex of some edge -- a primitive
  isotropic line lies in a primitive isotropic plane in an indefinite lattice
  of these ranks, so no vertex is isolated;
* the relation is the subgroup's own flag row read as endpoint pairs, through
  ``isotropic_orbit_representatives(2, flag=True)`` -- a different public call
  than ``tits_building_incidence()``, so the two routes check each other;
* the line cusp an edge names is the one cusp of the row that contains the
  edge's line, and the same holds for the plane; a vertex read off any
  invariant of the line has to give that;
* the relation is decided by the divided classes alone: for a primitive
  isotropic line ``x = <v>`` with divided class ``c = [v / div(v)]`` in ``A_L``
  the ``rho(Gamma)``-orbit of the class pair ``{c, -c}`` is an invariant of the
  ``Gamma``-orbits of lines (D. Dutour Sikiri\'c and K. Hulek,
  arXiv:2302.01679v2, Lemma 3.6, printed p. 22, is the reduction the row is
  split by), so ``tits_building_incidence_by_divided_classes()`` returns the
  flag row's endpoint pairs without building a subobject (#585), and two of its
  records with one line vertex carry one class datum;
* the records are points of a finite ordered set: each hashes, its hash agrees
  with its equality, and two edges are equal exactly when they have the same
  endpoints, so the returned set identifies repeated edges and nothing else
  (``FiniteOrderedSets``).

**The forced counts, both computed and neither typed.**  ``Otilde`` is the
kernel of the discriminant representation, so on a lattice with
``|O(A_L)| = 1`` it *is* ``O(L)``, and ``Otilde+ = ker(rho, sn_RR)`` is
``O^+(L)``; both kernel rows and both incidences are then the ambient ones, and
that is the first check.  On a lattice with a non-trivial discriminant image
the rows split -- on ``U + U(2)`` each kernel row has three line cusps
and two plane cusps of its own, and the flag row's four endpoint pairs are a
strict subset of the six pairs of the two rows -- and the comparison that still
holds is ``Otilde+ <= Otilde``: a subgroup has at least as many cusps of each
kind as its supergroup.

**What a row retains (#381).**  Where the subgroup is invariant under conjugation
by an ambient isometry, one covering of a plane's lines is the covering of every
plane, carried there by the composite of the two planes' registered lifts, and
the row computes it once: one covering per ambient flag orbit, retained at the
one plane it was computed at.  The isometry that placed a carried line is read while its plane's edge
certificates are made, and the certificate retains its own transporter, so the quotient
releases it: a line of an edge over a plane that computed no covering keeps no
transport datum, and at most as many edges keep one as the retained coverings
have flags.  On ``T_Co`` that datum would be three objects for each of 189720
planes.

**The lattices.**  On every push: ``U + U``, unimodular, and ``U + U(2)``, whose
discriminant group has order four and whose image has order two.  Both have rank
four, the least rank with a primitive isotropic plane, and the second has more
than one cusp of each kind, so a wrong edge can show.  Every night, each
under the same test: ``6JRS = U + U + <-2>`` and ``U + U + <-4>``, rank five with
the same two orders of ``O(A_L)``.  No lattice-database card holds a row of
either (lattice-database#13), and none holds a ``T_Co`` row
(lattice-database#7), so no number here is a card value: each is computed.

The ``U + U(2) + <2k>`` family is not among them although the driver runs two
of its members: its rows are the driver's, in the image's plain interpreter, and
the relation this file gates is already read on these four lattices.
A plane of that family is a rank-two module carrying the zero form, so every
primitive vector of one of them spans a null line in it, and the basis
``ModuleAutomorphismGroup.flag_stabilizer`` adapts to such a line is gated by
``tests/lattices/test_an_adapted_basis_of_a_null_flag_is_a_basis.sage``.

Each kernel row of the two rank-five lattices has one edge over one line and one
plane cusp; each kernel row of ``U + U(2)`` has four edges.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403


def _6jrs():
    r"""``6JRS = U + U + <-2>``: rank five, ``|A_L| = 2`` and ``|O(A_L)| = 1``."""
    return Lattices(ZZ)("U") + Lattices(ZZ)("U") + Lattices(ZZ)([[-2]])


def _u_u_m4():
    r"""``U + U + <-4>``: rank five, ``|A_L| = 4`` and ``|O(A_L)| = 2``."""
    return Lattices(ZZ)("U") + Lattices(ZZ)("U") + Lattices(ZZ)([[-4]])


def _kernel_rows(lattice):
    r"""``Otilde = ker rho`` and ``Otilde+ = ker(rho, sn_RR)``, built as the drivers build them."""
    stable = lattice.stable_orthogonal_group()
    return (
        ("Otilde", stable),
        ("Otilde+", stable.intersection(lattice.O_plus())),
    )


def _contained(line, plane) -> bool:
    r"""Whether the retained generator of the line term lies in the plane term."""
    inclusion = line.inclusion()
    domain = inclusion.domain()
    label = next(iter(domain.module_generating_set()))
    return bool(plane.inclusion().is_in_image(inclusion(domain.module_generator(label))))


def _position(cusps, cusp):
    r"""The position of ``cusp`` among ``cusps``, or ``None`` when it is not one of them."""
    for position, candidate in enumerate(cusps):
        if candidate is cusp or candidate == cusp:
            return position
    return None


def _only_cusp_containing(cusps, term):
    r"""The one cusp of the row that contains ``term``, by the cusp's own witness.

    Every primitive isotropic subobject of the row's rank lies in exactly one
    cusp of the row: the cusps are its orbits.
    """
    containing = tuple(cusp for cusp in cusps if cusp.transporter_witness(term) is not None)
    assert cardinal(sum(1 for _ in containing)) == cardinal(1)
    return containing[0]


def _flag_pairs(subgroup):
    r"""The subgroup's flag row read as (line cusp, plane cusp) positions.

    The route is ``isotropic_orbit_representatives(2, flag=True)``, the
    subgroup's own orbits of flags: each flag's line is carried to exactly one
    of the line row's cusps and its plane to exactly one of the plane row's,
    by the cusp's own transporter witness, so the pair of positions is the
    incidence pair the flag witnesses.  This is the relation the incidence call
    must return, computed through a different public call.
    """
    lines = tuple(subgroup.cusps(1))
    planes = tuple(subgroup.cusps(2))
    pairs = set()
    for flag in subgroup.isotropic_orbit_representatives(2, flag=True):
        line, plane = flag.terms()
        pairs.add(
            (
                _position(lines, _only_cusp_containing(lines, line)),
                _position(planes, _only_cusp_containing(planes, plane)),
            )
        )
    return pairs


def _position_by_span(cusps, cusp):
    r"""The position of ``cusp`` among ``cusps`` by its span, or ``None``.

    The divided-class route walks the plane row itself and drops each plane as
    it goes, so its plane vertices are cusps of the same row and not the same
    objects; the span is the canonical name both walks give a cusp, and
    distinct cusps of one row have distinct spans.
    """
    for position, candidate in enumerate(cusps):
        if candidate.span() == cusp.span():
            return position
    return None


def _assert_the_divided_classes_decide_the_relation(subgroup, relation) -> None:
    r"""The divided-class route returns ``relation``, one class datum to a line vertex."""
    decided = subgroup.tits_building_incidence_by_divided_classes()
    lines = tuple(subgroup.cusps(1))
    planes = tuple(subgroup.cusps(2))
    records = tuple(decided)
    assert set([
        (_position_by_span(lines, record.line_cusp()), _position_by_span(planes, record.plane_cusp()))
        for record in records
    ]) == relation
    for record in records:
        assert record.subgroup() is subgroup
        assert record.lattice() is subgroup.supergroup().domain()
        assert record.line_cusp() in lines
        assert record.plane_cusp() in planes
    for position, first in enumerate(records):
        for second in records[position + 1:]:
            if first.line_cusp() is second.line_cusp():
                assert first.divided_classes() == second.divided_classes()
    _assert_records_are_points(decided)


def _assert_one_covering_per_row_and_no_carried_line(subgroup) -> None:
    r"""The row computes one covering per ambient flag orbit, carries it, and keeps no carried line."""
    incidences = tuple(subgroup.tits_building_incidence())
    quotient = subgroup.finite_character_quotient()
    planes = tuple(subgroup.cusps(2))
    source_row = tuple(subgroup.supergroup().isotropic_orbit_representatives(2, flag=True))
    # The premise: two source families over two planes, so a covering computed per
    # plane is four, one computed per row is two, and "the covering's lines" and
    # "the carried lines" are different sets.
    assert cardinal(sum(1 for _ in source_row)) == cardinal(2)
    assert subgroup.cusps(2).cardinality() == cardinal(2)
    covering_planes = []
    covering_flags = 0
    for source, _flag in enumerate(source_row):
        # One plane of the row computed this family; the row's other plane is the
        # same family carried there, so it answers for it nowhere.
        computed = [
            (cusp.span(), covering[1])
            for cusp in planes
            for covering in (quotient.isotropic_covering_of(cusp.representative(), source),)
            if covering is not None
        ]
        assert cardinal(sum(1 for _ in computed)) == cardinal(1)
        span, flags = computed[0]
        covering_planes.append(span)
        covering_flags += sum(1 for _ in flags)
    assert any(cusp.span() not in covering_planes for cusp in planes)
    kept = [
        incidence
        for incidence in incidences
        if quotient.isotropic_transport_of(incidence.line()) is not None
    ]
    assert all(incidence.plane_cusp().span() in covering_planes for incidence in kept)
    assert sum(1 for _ in kept) <= covering_flags


def _assert_records_are_points(incidences) -> None:
    r"""The incidence records hash, with a hash that agrees with their equality.

    ``FiniteOrderedSets`` states the rule and relies on it: each point of a
    finite ordered set hashes, and the hash agrees with the equality, because
    the set's inverse enumeration is a hash table of its points.  Two records
    are one edge exactly when they have the same line and plane cusps -- the
    relation, not the flag certificate -- so the table holds one key per edge
    and no edge is lost.
    """
    records = tuple(incidences)
    for first in records:
        for second in records:
            assert (first == second) == (
                first is second
                or (
                    first.line_cusp() is second.line_cusp()
                    and first.plane_cusp() is second.plane_cusp()
                )
            )
    positions = dict()
    for position, record in enumerate(records):
        positions[record] = position
    assert tuple(positions[record] for record in records) == tuple(
        range(incidences.cardinality().finite_value())
    )


def _assert_kernel_incidence_contract(subgroup):
    r"""Assert every guarantee of a kernel incidence row and return its edge set.

    The flag row is read first: its cusps are found by a transporter witness,
    which reads the state the incidence routes register in the character
    quotient, so a flag row read after them is a row read through them.
    The divided-class route is read second: it consumes the planes' lifts as it
    walks, and the certificate route releases them.
    """
    relation = _flag_pairs(subgroup)
    _assert_the_divided_classes_decide_the_relation(subgroup, relation)
    incidences = subgroup.tits_building_incidence()
    lines = tuple(subgroup.cusps(1))
    planes = tuple(subgroup.cusps(2))
    line_vertices = set()
    plane_vertices = set()
    retained = []
    for incidence in tuple(incidences):
        assert incidence.subgroup() is subgroup
        assert _contained(incidence.line(), incidence.plane())
        witness = incidence.plane_transporter() * ~incidence.line_transporter()
        assert witness in subgroup
        assert _contained(
            witness.transport_isotropic_object(incidence.line_cusp().representative()),
            incidence.plane_cusp().representative(),
        )
        assert incidence.line_cusp() in lines
        assert incidence.plane_cusp() in planes
        assert (
            incidence.line_transporter().transport_isotropic_object(incidence.line())
            in incidence.line_cusp()
        )
        assert (
            incidence.plane_transporter().transport_isotropic_object(incidence.plane())
            in incidence.plane_cusp()
        )
        assert _only_cusp_containing(lines, incidence.line()) == incidence.line_cusp()
        assert _only_cusp_containing(planes, incidence.plane()) == incidence.plane_cusp()
        retained.append((incidence.line_cusp(), incidence.plane_cusp()))
        line_vertices.add(incidence.line_cusp())
        plane_vertices.add(incidence.plane_cusp())
    for position, first in enumerate(retained):
        for second in retained[position + 1:]:
            assert not (first[0] is second[0] and first[1] is second[1])
    for cusp in lines:
        assert cusp in line_vertices
    for cusp in planes:
        assert cusp in plane_vertices
    _assert_records_are_points(incidences)
    assert set([
        (_position(lines, incidence.line_cusp()), _position(planes, incidence.plane_cusp()))
        for incidence in tuple(incidences)
    ]) == relation
    return incidences


@pytest.mark.parametrize(
    "lattice",
    [
        pytest.param(NamedLattices.U + NamedLattices.U, id="U+U"),
        pytest.param(_6jrs(), id="6JRS", marks=pytest.mark.hard_computation(push_case="the same test at U+U")),
    ],
)
def test_the_kernel_rows_are_the_ambient_rows_where_the_discriminant_group_has_one_isometry(lattice) -> None:
    r"""``|O(A_L)| = 1``: ``Otilde = O(L)`` and ``Otilde+ = O^+(L)``, rows and incidences alike.

    The certificates of a kernel edge are read where a kernel row differs from its ambient row,
    in ``test_the_kernel_rows_join_lines_to_their_planes``.
    """
    assert lattice.discriminant_group().orthogonal_group().cardinality() == cardinal(1)
    for label, subgroup in _kernel_rows(lattice):
        ambient = lattice.Aut() if label == "Otilde" else lattice.O_plus()
        incidences = subgroup.tits_building_incidence()
        assert subgroup.cusps(1).cardinality() == ambient.cusps(1).cardinality()
        assert subgroup.cusps(2).cardinality() == ambient.cusps(2).cardinality()
        assert incidences.cardinality() == ambient.tits_building_incidence().cardinality()
        assert incidences.cardinality() == cardinal(1)


@pytest.mark.parametrize(
    "row",
    [
        pytest.param(0, id="Otilde"),
        pytest.param(1, id="Otilde+", marks=pytest.mark.hard_computation(push_case="the same test for Otilde, and both rows of U+U")),
    ],
)
def test_the_kernel_rows_join_lines_to_their_planes(row) -> None:
    r"""``U + U(2)``: three line and two plane cusps, four edges, one covering per ambient flag orbit.

    ``|O(A_L)| = 2``, so neither kernel row is the ambient one.
    """
    lattice = NamedLattices.U + NamedLattices.U_2
    assert lattice.discriminant_group().orthogonal_group().cardinality() == cardinal(2)

    _label, subgroup = _kernel_rows(lattice)[row]
    assert _assert_kernel_incidence_contract(subgroup).cardinality() == cardinal(4)
    assert subgroup.cusps(1).cardinality() == cardinal(3)
    assert subgroup.cusps(2).cardinality() == cardinal(2)
    _assert_one_covering_per_row_and_no_carried_line(subgroup)


@pytest.mark.hard_computation(push_case="test_the_kernel_rows_join_lines_to_their_planes[Otilde]")
def test_the_kernel_rows_of_u_u_m4_join_one_line_to_one_plane() -> None:
    r"""``U + U + <-4>``: a divided class of order four, one cusp of each kind and one edge."""
    for _label, subgroup in _kernel_rows(_u_u_m4()):
        assert _assert_kernel_incidence_contract(subgroup).cardinality() == cardinal(1)
        assert subgroup.cusps(1).cardinality() == cardinal(1)
        assert subgroup.cusps(2).cardinality() == cardinal(1)
