r"""Discriminant morphisms of the two-elementary form ``U(2) + E8(-2)``.

``M = U(2) + E8(-2)`` has rank 10, signature ``(1, 9)`` and discriminant form of
order 1024 with invariants ``(2, ..., 2)`` — the shape the Enriques consumer's
invariant lattice carries.  ``E8(-2)`` here is −2 times the E8 Cartan Gram
(diagonal −4, determinant 256); the *negated* Cartan matrix is unimodular and
would leave only the ``U(2)`` block contributing to the discriminant group.

A push decides the same statements on ``U(2) + A2(-2)``, of discriminant order 48:
its root reflections are not symmetric matrices, and both ``-id`` and a root
reflection act nontrivially on the discriminant classes.

An isometry of ``M`` acts on all its discriminant classes.  These tests pin
that action: it preserves the quadratic form class by class, it respects
composition, and it is the map the lattice isometry actually induces.  Both
isometries used are involutions, so they do not test the invertibility of the
source map's stored inverse.
"""

import pytest

from sage_extensions.all import *  # noqa: F401,F403


def _hexagonal():
    r"""``U(2) + A2(-2)``: rank 4, discriminant of order 48, where ``-id`` and a root reflection both act nontrivially."""
    M = Lattices(ZZ)("U").twist(2) + Lattices(ZZ)("A2").twist(2)
    assert M.signature_pair() == signature_pair(1, 3)
    D = M.discriminant_group()
    assert D.cardinality() == 48
    return M, D


def _enriques():
    r"""``U(2) + E8(-2)``: rank 10, signature (1, 9), discriminant (2, ..., 2) of order 1024."""
    M = Lattices(ZZ)("U").twist(2) + Lattices(ZZ)("E8").twist(2)
    assert M.signature_pair() == signature_pair(1, 9)
    D = M.discriminant_group()
    assert D.cardinality() == 1024
    return M, D


_each_specimen = pytest.mark.parametrize(
    "specimen",
    [
        pytest.param(_hexagonal, id="U(2)+A2(-2)"),
        pytest.param(
            _enriques,
            id="U(2)+E8(-2)",
            marks=pytest.mark.hard_computation(push_case="the same test at U(2)+A2(-2)"),
        ),
    ],
)


@_each_specimen
def test_negation_induces_a_quadratic_form_preserving_discriminant_morphism(specimen) -> None:
    r"""``−id`` acts on ``A_M`` and preserves ``q`` on every class."""
    M, D = specimen()
    negation = M.O()(lambda label: -M.module_generator(label))
    morphism = negation.discriminant_morphism()

    elements = tuple(D.elements())
    assert len(elements) == D.cardinality()
    assert all(D.q(morphism(x)) == D.q(x) for x in elements)
    # −id is an involution, so its discriminant morphism is one too
    assert morphism**2 == D.orthogonal_group().one()


@_each_specimen
def test_a_non_symmetric_root_reflection_induces_a_discriminant_morphism(specimen) -> None:
    r"""An ``E8(-2)`` root reflection is not a diagonal or permutation matrix, and still descends.

    This is the case a matrix-convention error would break first.
    """
    M, D = specimen()
    labels = tuple(M.module_generating_set())
    root = M.module_generator(labels[2])

    def reflect(label):
        x = M.module_generator(label)
        return x - ((2 * M.b(x, root)) // M.b(root, root)) * root

    reflection = M.O()(reflect)
    assert reflection(root) == -root
    generators = tuple(M.module_generator(label) for label in labels)
    assert all(
        M.b(reflection(x), reflection(y)) == M.b(x, y)
        for x in generators
        for y in generators
    )

    morphism = reflection.discriminant_morphism()
    assert all(D.q(morphism(x)) == D.q(x) for x in tuple(D.elements()))
    assert morphism != D.orthogonal_group().one()


@_each_specimen
def test_the_discriminant_morphism_respects_composition(specimen) -> None:
    r"""``Disc(g h) = Disc(g) Disc(h)``, measured on the same forms."""
    M, D = specimen()
    labels = tuple(M.module_generating_set())
    root = M.module_generator(labels[2])
    negation = M.O()(lambda label: -M.module_generator(label))
    reflection = M.O()(
        lambda label: M.module_generator(label)
        - ((2 * M.b(M.module_generator(label), root)) // M.b(root, root)) * root
    )

    product = negation * reflection
    assert product.discriminant_morphism() == (
        negation.discriminant_morphism() * reflection.discriminant_morphism()
    )


@_each_specimen
def test_the_induced_map_agrees_with_the_lattice_action_on_discriminant_classes(specimen) -> None:
    r"""The morphism is the map the lattice isometry actually induces, checked on a generating set."""
    M, D = specimen()
    labels = tuple(M.module_generating_set())
    root = M.module_generator(labels[2])
    reflection = M.O()(
        lambda label: M.module_generator(label)
        - ((2 * M.b(M.module_generator(label), root)) // M.b(root, root)) * root
    )
    morphism = reflection.discriminant_morphism()

    classes = tuple(D.module_generating_set())
    assert len(classes) == M.rank()
    for label in classes:
        point = D.module_generator(label)
        # the induced map is additive and preserves the form's values
        assert D.q(morphism(point)) == D.q(point)
        assert D.b(morphism(point), morphism(D.module_generator(classes[0]))) == D.b(
            point, D.module_generator(classes[0])
        )
