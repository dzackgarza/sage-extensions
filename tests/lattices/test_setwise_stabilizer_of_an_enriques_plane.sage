r"""The setwise stabilizer of a primitive isotropic plane of $T_{\mathrm{En}}$ (#295).

The consumer is the plane half of #286: the divided-class plane call of #321 takes
generators of $G_x = \mathrm{Stab}_{O(L)}(P)$, and the natural source of them is
`Isom(L).stabilizer(P, action="setwise")`.  On $7858c09d97$ and on $d35c72c7$
that call returns for the Coble ambient $B = U \oplus U \oplus I_{0,7}$ but not
for the Enriques period lattice: the port's rank-two branch converts each
rational generator of its integral-structure action to an integral isometry by
`integral_restriction`, and on $T_{\mathrm{En}}$ that conversion did not return:
three periodic faulthandler dumps of one run
(`.tmp/issue295e-stack.log`) name
`isotropic_induction.py:304 _stabilizer_generators -> lattices.py:3202
integral_isometry -> lattice_morphisms.py:1549 integral_restriction -> ... ->
module_morphisms.py:1117 _call_`, so the wall is the per-generator rationality
check of the port's rational stabilizer generators, not the port's orbit
computation.

What is asserted, and what is not:

* every generator the call returns is an isometry of $T_{\mathrm{En}}$ and
  carries the plane onto itself;
* every generator has a discriminant image in $O(q_{T_{\mathrm{En}}})$.

The index agreement is *not* asserted here, and that is a defect of this module
rather than of the construction.  Feeding these generators to
`O(T_En).isotropic_plane_orbits(..., stabilizer_generators=...)`, the #321 route,
does not reach the sandwich: the call realizes each orbit by a right-coset
transversal of the port's Eichler model, and that conversion raises
`TypeError: int() argument must be a string, a bytes-like object or a real
number, not 'OwnedJoinCategory.element_class'` at
`sage_indefinite_port/indefinite/recursive.py:154` via
`eichler.py:488 right_coset_transversal -> eichler.py:464 stabilizer_of_lattice`
(`.tmp/issue295-green-enriques-plane.log`).  The port is paused, so that is
recorded for filing and not repaired here; what the index would be compared
against is card `029J`'s Otilde+ row, read by tag through
`sage_extensions.lattice_database.card_plane_orbit_row`, whose citation is
D. Dutour Sikirić and K. Hulek, §3.6 (the Tits building), p. 22: the images of
the stabilizers of Sterk's $P_1$ and $P_2$ have index $527$ and $23715$ in
$\rho(O(T_{\mathrm{En}}))$.

No count of this module's own computation is asserted.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403

SMALL_AND_ENRIQUES = pytest.mark.parametrize(
    "lattice",
    (
        pytest.param(
            Lattices(ZZ)("U") + Lattices(ZZ)([[0, 2], [2, 0]]) + Lattices(ZZ)([[-4, 0], [0, -4]]),
            id="U+U(2)+2<-4>",
        ),
        pytest.param(
            NamedLattices.TEn,
            id="TEn",
            marks=pytest.mark.hard_computation(push_case="the same test at U+U(2)+2<-4>"),
        ),
    ),
)
"""Two lattices with a plane of each kind.

`U+U(2)+2<-4>` has the two planes `_enriques_plane_representatives` names, with `J = diag(1,2)` and
`J = 2 I`, the second without a complement, on a negative part of rank two in
place of the rank eight of `T_En`.
"""



def _enriques_plane_representatives(lattice):
    r"""Sterk's two $O(T_{\mathrm{En}})$-orbit representatives of primitive isotropic planes.

    $P_1 = \mathbb{Z} e_1 + \mathbb{Z} e_3$ and
    $P_2 = \mathbb{Z}(2e_1 + 2e_2 + w) + \mathbb{Z} e_3$ with $w$ a vector of
    $E_8(-2)$ of norm $-8$: H. Sterk, *Compactifications of the period space of
    Enriques surfaces, Part I*, Math. Z. 207 (1991), Proposition 4.6 (p. 29), in
    the standard bases $(e_1, e_2)$ of $U$ and $(e_3, e_4)$ of $U(2)$ that
    Dutour Sikirić--Hulek, §3.6, p. 22, use.
    """
    basis_elements = list(lattice.module_generators())
    first, second, third = basis_elements[0], basis_elements[1], basis_elements[2]
    w = basis_elements[4] + basis_elements[5]
    assert lattice.q(w) == ZZ(-8)
    return (
        lattice.primitive_isotropic_subobject(first, third),
        lattice.primitive_isotropic_subobject(2 * first + 2 * second + w, third),
    )


def _is_an_isometry(lattice, generator) -> bool:
    r"""Whether ``generator`` preserves the form of ``lattice`` on a generating set."""
    vectors = tuple(lattice.module_generators())
    images = tuple(generator(vector) for vector in vectors)
    return all(
        lattice.b(image, other) == lattice.b(vector, source)
        for vector, image in zip(vectors, images, strict=True)
        for source, other in zip(vectors, images, strict=True)
    )


def _carries_plane_onto_itself(plane, generator) -> bool:
    r"""Whether ``generator`` maps the plane into itself by an invertible endomorphism.

    $\iota(g(P)) \subseteq \iota(P)$ with an invertible induced endomorphism is
    the set equality $g(P) = P$: the image is a submodule of the same rank, and
    invertibility of the induced map forces its index to be one.
    """
    inclusion = plane.inclusion()
    domain = inclusion.domain()
    labels = tuple(domain.module_generating_set())
    images = [generator(inclusion(domain.module_generator(label))) for label in labels]
    if not all(inclusion.is_in_image(image) for image in images):
        return False
    matrix_entries = [
        [int(inclusion.lift(image).to_vector()(label)) for image in images] for label in labels
    ]
    (a, b), (c, d) = matrix_entries
    return abs(a * d - b * c) == 1


@SMALL_AND_ENRIQUES
def test_every_setwise_stabilizer_generator_is_an_isometry_preserving_the_plane(lattice) -> None:
    r"""The public call returns generators of the parabolic at $P_1$, one by one checked.

    Each generator is an isometry of $T_{\mathrm{En}}$, carries $P_1$ onto
    itself, and passes through
    $T_{\mathrm{En}}.\mathrm{discriminant\_representation}()$.  The generators
    are the unipotent radical's Eichler transvections, the reflections of the
    Levi factor on $P_1^\perp/P_1$ and the integral Levi lifts of the elementary
    matrices of $GL(P_1)$.
    """
    plane = _enriques_plane_representatives(lattice)[0]
    assert plane.module_rank() == cardinal(2)
    assert plane.is_primitive() is True

    family = lattice.Aut().stabilizer(plane, action="setwise").group_generators()
    assert family.cardinality() != cardinal(0)

    orthogonal = lattice.discriminant_group().orthogonal_group()
    rho = lattice.discriminant_representation()
    for generator in family:
        assert _is_an_isometry(lattice, generator) is True
        assert _carries_plane_onto_itself(plane, generator) is True
        assert rho(generator) in orthogonal
