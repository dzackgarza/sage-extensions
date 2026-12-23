from sage_extensions.all import NamedLattices
from sage_extensions.coble import _coble_discriminant_point
from sage_extensions.categories.group.predicate_subgroups import (
    PreimageSubgroups,
    KernelSubgroups,
)

lattice = NamedLattices.Tco
point = _coble_discriminant_point(lattice)
full = lattice.Aut().discriminant_point_stabilizer(point)
restricted = full.intersection(lattice.O_plus())
positive = lattice.O_plus()
print(
    "full identity/equality",
    [
        (component is full, component == full)
        for component in restricted.intersected_subgroups()
    ],
)
print(
    "positive identity/equality",
    [
        (component is positive, component == positive)
        for component in restricted.intersected_subgroups()
    ],
)
for component in restricted.intersected_subgroups():
    print("component type", type(component))
    print(
        "preimage",
        component in PreimageSubgroups(lattice.Aut()),
        "kernel",
        component in KernelSubgroups(lattice.Aut()),
    )
    if component in PreimageSubgroups(lattice.Aut()):
        morphism = component.preimage_morphism()
        target = component.target_subgroup()
        print(
            "morphism",
            type(morphism),
            "domain",
            morphism.domain(),
            "codomain",
            morphism.codomain(),
        )
        print("target type", type(target), "target cardinality", target.cardinality())
        print("target generators", len(tuple(target.group_generators())))
        print(
            "target fixes point",
            all(
                frozenset(generator(class_) for class_ in point) == point
                for generator in target.group_generators()
            ),
        )
        print(
            "discriminant morphism same",
            morphism == lattice.discriminant_representation(),
        )
    if component in KernelSubgroups(lattice.Aut()):
        print("kernel morphism", component.kernel_morphism())
print("full target cardinality", full.target_subgroup().cardinality())
print(
    "positive one in it", lattice.reflection(lattice.module_generator("h")) in positive
)
