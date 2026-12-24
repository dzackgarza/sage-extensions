r"""Enumerating a finite discriminant module, and deciding its characteristic classes.

A finite discriminant module ``A = A_L`` has order ``|det L|``, and its classes
are the cosets of ``L`` in ``L^#``: ``q`` is the descended norm and ``b`` its
polar pairing, so ``q(a + a') = q(a) + q(a') + 2b(a, a')``.  The finite ordered
set built from a chosen enumeration refuses two equal points at two positions,
so an enumeration of ``|A|`` points lists every class exactly once, and one class
costs one class whatever the order of ``A``.

A class ``c`` is characteristic when ``b(c, a) = q(a)`` modulo ``1`` for every
class ``a``: H. Ito and H. Ohashi, *Classification of involutions on Enriques
surfaces*, arXiv:1302.2316v3, Section 2.  Reading that condition over a
generating family rather than over every class is a consequence of ``2b`` being
integer-valued, which makes ``q`` modulo the integers a homomorphism.  The
hypothesis is not free: it holds on ``A_{<2> + U(2)^rank}`` and fails on
``<4>``, ``[[2, 1], [1, 2]]`` and ``<2> + <6>``, and each of those is exhibited
against the definition.  On a module where the hypothesis holds, the decision is
compared with the definition on every class at ranks two and four: the classes
that are not generators are the ones a decision reading the defining family
instead of the module would miss.
"""

import pytest

from sage_extensions.all import *


def _discriminant_module(rank: int):
    r"""Return ``A_{<2> + U(2)^rank}``, of order ``2^(2 rank + 1)``."""
    return (NamedLattices.Z_2 + NamedLattices.U_2**rank).discriminant_group()


def _enumerates_each_class_once(lattice) -> bool:
    r"""Whether ``A_L`` has order ``|det L|`` and is enumerated once per class.

    The order is read off the Gram matrix, so it is not the module's own
    answer, and the enumeration refuses two equal points at two positions.
    """
    module = lattice.discriminant_group()
    return (
        module.cardinality() == abs(int(lattice.gram_matrix().determinant()))
        and module.elements().cardinality() == module.cardinality()
    )


def _doubled_pairing_is_integral(module) -> bool:
    r"""Whether ``2 b(a, a')`` is an integer for every pair of classes of ``module``.

    This is the hypothesis a characteristic class needs, read as the definition
    of the pairing states it: over every pair of classes, not from a generating
    family.
    """
    classes = tuple(module.elements())
    return all(
        2 * module.b(left, right).lift() in ZZ
        for left in classes
        for right in classes
    )


def _characteristic_by_the_definition(module):
    r"""The classes ``c`` of ``module`` with ``q(a) - b(a, c)`` an integer for every ``a``.

    The definition is read over the whole module, and it short-circuits: a
    class that is not characteristic is decided by its first witness, and only
    a characteristic one is read against all ``|A|`` classes.  ``q`` does not
    depend on the class under test, so it is read once per class.
    """
    classes = tuple(module.elements())
    norms = tuple(module.q(a).lift() for a in classes)
    return tuple(
        candidate
        for candidate in classes
        if all(
            norm - module.b(a, candidate).lift() in ZZ
            for a, norm in zip(classes, norms)
        )
    )


def _compare_every_characteristic_decision_with_definition(module):
    r"""Compare every public decision with the literal definition, and count both.

    The expected answer is computed only from ``q`` and ``b`` on all classes.
    Each actual call and its expected answer precede the next candidate, so a
    returned comparison count records the decisions actually made rather than
    the size of a sample chosen in advance.  The second count is the number of
    characteristic classes certified by the independent definition.
    """
    classes = tuple(module.elements())
    norms = tuple(module.q(a).lift() for a in classes)
    comparison_count = 0
    characteristic_count = 0
    for candidate in classes:
        characteristic_by_definition = all(
            norm - module.b(a, candidate).lift() in ZZ
            for a, norm in zip(classes, norms, strict=True)
        )
        assert candidate.is_characteristic() is characteristic_by_definition, (
            f"{candidate} has the wrong characteristic decision"
        )
        comparison_count += 1
        if characteristic_by_definition:
            characteristic_count += 1
    return comparison_count, characteristic_count


def test_a_two_elementary_discriminant_module_enumerates_each_class_once(record_property) -> None:
    r"""``A_{<2> + U(2)^rank}`` is enumerated once, for two ranks.

    ``|det(<2> + U(2)^rank)| = 2^(2 rank + 1)``, so the two enumerations are
    over 32 and 512 classes.  The finite ordered set refuses duplicate points;
    its cardinality and its complete iteration are both compared with the
    determinant-derived module order.  The native test report records wall times
    for first calls to ``elements()`` on these two specimens, with no timing assertion.
    """
    for rank in (2, 4):
        lattice = NamedLattices.Z_2 + NamedLattices.U_2**rank
        module = lattice.discriminant_group()
        cardinality = abs(int(lattice.gram_matrix().determinant()))
        started = walltime()
        elements = module.elements()
        elapsed = walltime(started)
        assert int(module.cardinality()) == cardinality
        assert elements.cardinality() == cardinality
        assert sum(1 for _ in elements) == cardinality
        record_property(f"enumeration_k_{rank}_cardinality", cardinality)
        record_property(f"enumeration_k_{rank}_wall_seconds", elapsed)
        record_property(
            f"enumeration_k_{rank}_seconds_per_element", elapsed / cardinality
        )


def test_a_cyclic_discriminant_module_of_order_4096_enumerates_each_class_once() -> None:
    r"""``A_{<4096>} = ZZ/4096`` is enumerated once: 4096 classes of one generator.

    The module is cyclic, so each of its classes is one coordinate of the
    module's generator: the enumeration is decided by the classes, not by the
    rank of the lattice.
    """
    assert _enumerates_each_class_once(Lattices(ZZ)([[4096]]))


def test_the_doubled_polar_form_is_integral_exactly_when_a_class_is_characteristic() -> None:
    r"""The module decides ``2b``, and a characteristic class exists exactly then.

    ``q`` modulo the integers is a homomorphism ``A -> QQ/ZZ`` exactly when
    ``2b`` is integer-valued, and ``b`` is nondegenerate on a discriminant
    module, so ``b(c, .) = q`` has a solution exactly on those modules.  The
    decision belongs to the module and is not the element's: it is asked of
    the module here as well as being implied by the definition, on specimens
    where the hypothesis holds and on specimens where it fails.
    """
    for lattice in (
        NamedLattices.Z_2,
        NamedLattices.U_2,
        Lattices(ZZ)([[4]]),
        Lattices(ZZ)([[2, 1], [1, 2]]),
        Lattices(ZZ)([[2, 0], [0, 6]]),
    ):
        module = lattice.discriminant_quadratic_form()
        integral = _doubled_pairing_is_integral(module)
        assert module.has_integral_doubled_polar_form() is integral
        assert bool(_characteristic_by_the_definition(module)) is integral


def test_a_class_is_characteristic_exactly_when_the_definition_says_so() -> None:
    r"""``is_characteristic`` agrees with the definition, class by class.

    Two ranks of ``A_{<2> + U(2)^rank}`` carry the hypothesis and three
    lattices violate it, so an implementation that reads a generating family
    without asking whether ``2b`` is integer-valued answers wrongly here: on
    ``<4>``, on ``[[2, 1], [1, 2]]`` and on ``<2> + <6>`` a generating family
    agrees with ``q`` on a class that the definition rejects.
    """
    for lattice in (
        NamedLattices.Z_2 + NamedLattices.U_2,
        NamedLattices.Z_2 + NamedLattices.U_2**2,
        Lattices(ZZ)([[4]]),
        Lattices(ZZ)([[2, 1], [1, 2]]),
        Lattices(ZZ)([[2, 0], [0, 6]]),
    ):
        module = lattice.discriminant_quadratic_form()
        classes = tuple(module.elements())
        assert (
            tuple(candidate for candidate in classes if candidate.is_characteristic())
            == _characteristic_by_the_definition(module)
        )


@pytest.mark.parametrize(
    "rank",
    [
        pytest.param(2, id="rank2"),
        pytest.param(4, id="rank4", marks=pytest.mark.hard_computation(push_case="the same test at rank2")),
    ],
)
def test_every_decision_agrees_with_the_definition(rank, record_property) -> None:
    r"""On ``A_{<2> + U(2)^rank}`` every class, generators and sums included, agrees.

    The module has one characteristic class, the ``<2>`` class of norm
    ``1/2``.  The definition is read independently through the actual formula
    ``q(a) - b(a, c) in ZZ`` for every pair of classes.  The comparison count
    must equal the determinant-derived module order, 32 or 512, so the check
    makes every decision rather than only those on zero, the generators and
    their pairwise sums.
    """
    lattice = NamedLattices.Z_2 + NamedLattices.U_2**rank
    module = lattice.discriminant_group()
    cardinality = abs(int(lattice.gram_matrix().determinant()))
    comparison_count, characteristic_count = (
        _compare_every_characteristic_decision_with_definition(module)
    )
    assert comparison_count == cardinality, (
        f"k={rank}: compared {comparison_count} of {cardinality} classes"
    )
    assert characteristic_count == 1
    record_property(f"comparison_k_{rank}_count", comparison_count)
    record_property(f"comparison_k_{rank}_cardinality", cardinality)
    record_property(
        f"comparison_k_{rank}_characteristic_classes", characteristic_count
    )


def test_the_zero_class_is_not_characteristic_when_the_norm_is_not_integer_valued() -> None:
    r"""On ``A_{<2> + U(2)^5}`` a generator has norm ``1/2``, so the zero class is not characteristic.

    ``b(0, a)`` vanishes for every class ``a``, so the zero class is
    characteristic exactly when ``q`` is integer-valued on ``A``.  The
    exhibited generator has ``q = 1/2``, which decides the zero class without
    asking about any other class.
    """
    module = _discriminant_module(5)
    assert any(
        module.q(generating_class).lift() == QQ(1) / QQ(2)
        for generating_class in module.module_generators()
    )
    assert module.zero().is_characteristic() is False
