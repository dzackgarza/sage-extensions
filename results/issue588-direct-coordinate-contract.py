r"""Compare direct coordinate planes with their normalized integral transports.

Run through the pinned Sage image. Every position in the bounded sample must
retain its exact span, primitive rank-two support, finite image, signed word,
spinor sheet, and normalized integral Gram isometry on both sheets.
"""

import json

from sage_extensions.all import *
from sage.all import ZZ as SageZZ
from sage.all import matrix
from sage_extensions.coble import (
    _direct_plane_subobject_at,
    _proper_plane_data,
    _standard_isometry,
)
from sage_extensions.categories.isotropic_orbits import _span_key


def _original_direct_plane_transport_at(lattice, position):
    data = _proper_plane_data(lattice)
    seed_matrices = data["seed_matrices"]
    assert 0 <= position < len(data["finite_transports"]) * len(seed_matrices)
    finite_position, seed_index = divmod(position, len(seed_matrices))
    letters = tuple(data["finite_transports"][finite_position]["word_from_base"])
    word = matrix.identity(SageZZ, 11)
    image = lattice.discriminant_group().O().one()
    root_images = tuple(action.discriminant_morphism() for action in data["roots"])
    for letter in letters:
        word = data["roots_matrices"][letter] * word
        image = root_images[letter] * image
    seed_image = data["seeds"][seed_index].discriminant_morphism()
    splitting = _standard_isometry(lattice, (word * seed_matrices[seed_index]).rows())
    spelling = tuple(letter + 1 for letter in letters)
    seed_letters = () if seed_index == 0 else (10 + seed_index,)
    flip = None
    if not lattice.O_plus().preimage_morphism()(splitting).is_one():
        flip = data["spinor_reverse"]
        splitting = splitting * flip
    assert lattice.O_plus().preimage_morphism()(splitting).is_one()
    assert splitting.discriminant_morphism() == image * seed_image
    return splitting, image * seed_image, spelling + seed_letters, flip


lattice = NamedLattices.Tco
data = _proper_plane_data(lattice)
comparisons = 0
for position in range(16):
    plane, image, spelling, flip = _direct_plane_subobject_at(lattice, position)
    normalized, normalized_image, letters, normalized_flip = _original_direct_plane_transport_at(
        lattice, position
    )
    assert flip is normalized_flip
    assert spelling == letters
    assert image == normalized_image
    assert plane.module_rank() == 2
    assert plane.is_primitive() is True
    assert plane.is_totally_isotropic() is True
    assert _span_key(plane) == _span_key(
        normalized.transport_isotropic_object(data["base"])
    )
    assert normalized.discriminant_morphism() == normalized_image
    assert normalized.domain().gram_tensor().pullback(
        normalized
    ) == normalized.domain().gram_tensor()
    comparisons += 1
print(json.dumps({"comparison_universe": 16, "agreements": comparisons}), flush=True)
