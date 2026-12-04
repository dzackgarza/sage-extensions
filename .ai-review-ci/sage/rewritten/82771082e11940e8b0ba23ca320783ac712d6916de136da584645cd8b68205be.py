r"""Exact coordinates name a lattice span without retaining its basis elements.

The public constructors share a live subobject for equal spanning coordinates,
but their weak construction records must not own the input vectors after the
caller drops both the vectors and the subobject.  The rational case is the
one-element spanning family produced by the generic Witt-splitting path: its
restricted Gram entry is an independent exact computation from the ambient
generator and the scalar ``3/2``.
"""

from sage_extensions.all import *  # noqa: F401,F403


def test_integral_coordinates_share_and_release_a_primitive_isotropic_plane() -> None:
    r"""The integral specimen retains canonical identity only while its plane is live."""
    lattice = Lattices(ZZ)("U") + Lattices(ZZ)([[Integer(0), Integer(2)], [Integer(2), Integer(0)]]) + Lattices(ZZ)([[-Integer(2)]])
    first = lattice.module_generator(Integer(0))
    second = lattice.module_generator(Integer(2))

    plane = lattice.primitive_isotropic_subobject(first, second)
    representative = lattice.primitive_isotropic_subobject(first, second)
    assert representative is plane
    assert plane.is_primitive() is True
    assert plane.is_totally_isotropic() is True

    plane_reference = weakref.ref(plane)
    del plane, representative, first, second
    gc.collect()
    assert plane_reference() is None


def test_rational_coordinates_are_exact_and_do_not_retain_the_spanning_vector() -> None:
    r"""A span of ``(3/2)e`` has Gram entry ``9/2``, canonical reuse, and weak storage."""
    lattice = Lattices(QQ)([[Integer(2)]])
    coordinate = QQ(Integer(3)) / QQ(Integer(2))
    first = lattice.scalar_multiple(coordinate, lattice.module_generator(Integer(0)))
    rebuilt = lattice.scalar_multiple(coordinate, lattice.module_generator(Integer(0)))
    first_reference = weakref.ref(first)
    rebuilt_reference = weakref.ref(rebuilt)

    span = lattice.subobject_on((first,))
    representative = lattice.subobject_on((rebuilt,))
    assert representative is span
    assert span.module_rank() == cardinal(Integer(1))
    assert span.gram_tensor()[Integer(0), Integer(0)] == Integer(2) * coordinate * coordinate

    span_reference = weakref.ref(span)
    del span, representative, first, rebuilt
    gc.collect()
    assert span_reference() is None
    assert first_reference() is None
    assert rebuilt_reference() is None