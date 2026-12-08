from sage_extensions.all import *


def test_split_definite_complement_extensions_are_finite_sets() -> None:
    lattice = Lattices(ZZ)("U")
    e, f = lattice.module_generators()
    vector = e + f
    for target in (vector, -vector):
        extensions = lattice.definite_complement_extensions(vector, target)
        assert extensions in Sets().Finite()
        assert extensions.cardinality() == 2
        assert all(g(vector) == target for g in extensions)
        assert Set(g.determinant() for g in extensions) == Set((ZZ(1), ZZ(-1)))
    empty = lattice.definite_complement_extensions(vector, e)
    assert empty in Sets().Finite()
    assert empty.cardinality() == 0
    assert empty.is_empty() is True


def test_nonsplit_definite_complement_extensions_are_finite_sets() -> None:
    lattice = Lattices(ZZ)([[1, 0], [0, -2]])
    e, f = lattice.module_generators()
    extensions = lattice.definite_complement_extensions(e, -e)
    assert extensions in Sets().Finite()
    assert extensions.cardinality() == 2
    assert all(g(e) == -e for g in extensions)
    assert Set(g(f) for g in extensions) == Set((f, -f))
