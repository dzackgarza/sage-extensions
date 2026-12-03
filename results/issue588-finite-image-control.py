r"""Separate the small kernel's plane cusps by their registered finite images."""

import json

from sage_extensions.all import *


lattice = Lattices(ZZ)("U") + Lattices(ZZ)([[0, 2], [2, 0]]) + Lattices(ZZ)([[-2]])
subgroup = lattice.stable_orthogonal_group()
quotient = subgroup.finite_character_quotient()
planes = tuple(subgroup.cusps(2))
images = tuple(
    quotient.registered_isotropic_discriminant_of_span(cusp.span())
    for cusp in planes
)
assert len(planes) == 2
assert all(
    images[left] != images[right]
    for left in range(len(images))
    for right in range(left + 1, len(images))
)
print(json.dumps({"plane_cusps": len(planes), "distinct_registered_finite_images": len(planes)}), flush=True)
