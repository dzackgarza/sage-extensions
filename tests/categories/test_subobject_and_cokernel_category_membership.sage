r"""Subobject, superobject, covering, covered, kernel and cokernel membership.

A subobject of ``B`` is an object together with its monomorphism into ``B``,
so membership is decided by the inclusion even when the kernel owner does not
join ``SubObject(B)``.  Dually, a quotient of ``B`` is decided by its
epimorphism out of ``B``.  The sign homomorphism ``S_3 -> C_2`` supplies both
its alternating kernel and its sign cokernel.
"""

from sage_extensions.all import *  # noqa: F401,F403


def _sign_and_objects():
    groups = Groups()
    symmetric = groups.S(3)
    cyclic = groups.C(2)
    group_generators = tuple(symmetric.group_generators())
    nontrivial = next(element for element in cyclic if element != cyclic.one())
    sign = groups.Mor(symmetric, cyclic)(
        {
            generator: nontrivial if generator.order() == 2 else cyclic.one()
            for generator in group_generators
        }
    )
    return groups, symmetric, cyclic, sign


def test_kernel_object_and_its_inclusion_are_subobjects_of_the_domain() -> None:
    groups, symmetric, _, sign = _sign_and_objects()
    subobjects = groups.SubObject(symmetric)
    kernel = sign.kernel()
    inclusion = kernel.inclusion()

    assert kernel in subobjects
    assert inclusion in subobjects
    assert subobjects.slice_category().arrow(subobjects(inclusion)) == inclusion
    assert kernel.cardinality() == cardinal(3)


def test_superobject_covering_covered_kernel_and_cokernel_membership() -> None:
    groups, symmetric, _, sign = _sign_and_objects()
    trivial = groups.C(1)
    identity_symmetric = groups.Mor(symmetric, symmetric).identity()
    identity_trivial = groups.Mor(trivial, trivial).identity()

    assert groups.SuperObject(trivial)(identity_trivial) in groups.SuperObject(trivial)
    assert groups.CoveringObject(trivial)(identity_trivial) in groups.CoveringObject(trivial)
    assert groups.CoveredObject(symmetric)(identity_symmetric) in groups.CoveredObject(symmetric)
    assert sign.kernel() in groups.Kernel(sign)
    assert sign.cokernel() in groups.Cokernel(sign)
    assert sign.cokernel_projection().codomain() is sign.cokernel()
