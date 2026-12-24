from sage_extensions.all import NamedLattices
from sage_extensions.coble import _direct_coble_restricted_subgroup


def point(lattice):
    form = lattice.discriminant_group()
    classes = {
        label: lattice.discriminant_class(
            lattice.primitive_dual(lattice.module_generator(label))
        )
        for label in lattice.module_generating_set()
    }
    closure = {form.zero()}
    for generator in (classes["ep"], classes["fp"]):
        closure |= {element + generator for element in closure}
    return frozenset(closure)


lattice = NamedLattices.Tco
marked_point = point(lattice)
full = lattice.Aut().discriminant_point_stabilizer(marked_point)
restricted = full.intersection(lattice.O_plus())
assert (
    _direct_coble_restricted_subgroup(
        restricted, restricted.finite_character_quotient()
    )
    is True
)

ordinary_positive = lattice.O_plus()
assert (
    _direct_coble_restricted_subgroup(
        ordinary_positive, ordinary_positive.finite_character_quotient()
    )
    is False
)

stable = lattice.stable_orthogonal_group()
assert (
    _direct_coble_restricted_subgroup(stable, stable.finite_character_quotient())
    is False
)

another_class = next(
    class_
    for class_ in lattice.discriminant_group().elements()
    if class_ != lattice.discriminant_group().zero()
)
another_full = lattice.Aut().discriminant_point_stabilizer(frozenset((another_class,)))
another = another_full.intersection(ordinary_positive)
assert (
    _direct_coble_restricted_subgroup(another, another.finite_character_quotient())
    is False
)
