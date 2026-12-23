r"""Coble lattice cusp candidates, its kernel's generator certificate, and a rank-ten Coxeter configuration."""

from sage.misc.cachefunc import cached_function

from sage_extensions.categories.sets.finite_ordered_sets import finite_ordered_set
from sage_extensions.categories.sets.indexed_families import (
    finite_indexed_family_from_values,
)
from sage_extensions.catalogue import Embeddings, NamedLattices
from sage_extensions.categories.coxeter_diagrams import CoxeterDiagrams

_KERNEL_GENERATOR_CERTIFICATE = (
    "certificates/coble_kernel_fifty_six_congruence_generators.json"
)
_KERNEL_GENERATOR_CERTIFICATE_SHA256 = (
    "9708165fc7b7e0d5fa27c613260030935bd63146e5e1257d2dca78063886ace1"
)
_PROPER_PLANE_CERTIFICATE = "certificates/cobble_proper_plane_stabilizer_image.json"
_PROPER_PLANE_CERTIFICATE_SHA256 = (
    "b29321a10f9170ecefbf468b29b5c9e0555d0b720e57ea3fa10aeb5bfa13b0cd"
)
_PARABOLIC_CERTIFICATE = "certificates/cobble_complete_plane_parabolic_generators.json"
_PARABOLIC_CERTIFICATE_SHA256 = (
    "a2af10a537cc16f4f555f318854b238d72254258a572d947d0ff775b99d87859"
)


@cached_function
def _kernel_generator_matrices():
    r"""The retained integral matrices of the Coble kernel's generator certificate, one tuple of rows each.

    The file is a package certificate: the digest above is checked before the
    matrices are read, so a changed or truncated file is refused rather than
    partially read.  Each entry's ``matrix_standard`` is the matrix of the
    isometry in the standard basis of
    \(T_{\mathrm{Co}} = \langle 2\rangle \oplus U(2) \oplus E_8(-2)\), whose
    columns are the images of the module generators.
    """
    from hashlib import sha256
    from importlib.resources import files
    from json import loads

    retained = (
        files("sage_extensions").joinpath(_KERNEL_GENERATOR_CERTIFICATE).read_bytes()
    )
    assert sha256(retained).hexdigest() == _KERNEL_GENERATOR_CERTIFICATE_SHA256, (
        f"the Coble kernel generator certificate {_KERNEL_GENERATOR_CERTIFICATE} does not "
        f"have the digest it is retained with"
    )
    certificate = loads(retained)
    assert certificate["generator_count"] == 56, (
        f"the Coble kernel generator certificate states {certificate['generator_count']} "
        f"generators, not the 56 its theorem states"
    )
    return tuple(
        tuple(tuple(int(entry) for entry in row) for row in item["matrix_standard"])
        for item in certificate["generators"]
    )


def _preserves_the_gram(gram, matrix) -> bool:
    r"""Whether the integral matrix ``matrix`` satisfies \(M^{\mathsf T} G M = G\) for ``gram`` \(= G\)."""
    from sage.all import matrix as sage_matrix

    matrix = sage_matrix(matrix)
    gram = sage_matrix(gram)
    return matrix.transpose() * gram * matrix == gram


def _named_generators(lattice):
    return {
        str(label): lattice.module_generator(label)
        for label in lattice.module_generating_set()
    }


def _read_certificate(path, digest):
    from hashlib import sha256
    from importlib.resources import files
    from json import loads

    retained = files("sage_extensions").joinpath(path).read_bytes()
    assert sha256(retained).hexdigest() == digest, (
        f"the retained Coble certificate {path} does not have its recorded SHA-256 digest"
    )
    return loads(retained)


@cached_function
def _standard_gram(lattice):
    labels = tuple(lattice.module_generating_set())
    return tuple(
        tuple(
            int(
                lattice.b(
                    lattice.module_generator(left), lattice.module_generator(right)
                )
            )
            for right in labels
        )
        for left in labels
    )


def _standard_vector(lattice, coefficients):
    labels = tuple(lattice.module_generating_set())
    assert len(coefficients) == len(labels)
    return lattice.linear_combination(
        {
            label: lattice.base_ring()(int(coefficient))
            for label, coefficient in zip(labels, coefficients, strict=True)
        }
    )


def _standard_isometry(lattice, rows, gram=None):
    gram = _standard_gram(lattice) if gram is None else gram
    assert _preserves_the_gram(gram, rows), (
        f"the matrix {rows} is not an isometry of {lattice} in its standard Coble basis"
    )
    labels = tuple(lattice.module_generating_set())
    order = len(labels)
    group = lattice.O()
    return group(
        {
            label: lattice.linear_combination(
                {
                    labels[right]: lattice.base_ring()(int(rows[right][left]))
                    for right in range(order)
                }
            )
            for left, label in enumerate(labels)
        }
    )


def _mask(vector):
    return sum((int(entry) & 1) << position for position, entry in enumerate(vector))


def _reflection_matrix(gram, root, integers):
    from sage.all import matrix

    norm = int(root * gram * root)
    assert norm in (-2, 2)
    return matrix(
        integers,
        11,
        11,
        lambda row, column: (
            int(row == column)
            - (2 // norm)
            * root[row]
            * sum(gram[k, column] * root[k] for k in range(11))
        ),
    )


@cached_function
def _proper_plane_data(lattice):
    r"""The checked direct finite section and its integral Coble lifts.

    The odd-unimodular neighbor ``B`` has the same integral coordinates as
    ``T_Co = B(2)``. Its 527 nonzero classes with ``B(v,v) = 0 mod 4`` are the
    nonzero isotropic classes of the discriminant quadratic form of ``B(2)``.
    Permutation groups on those classes independently decide the orders and
    right-coset distinctions used by the plane section; no headline order in
    either JSON package is an oracle for these computations.
    """
    from sage.all import ZZ as SageZZ
    from sage.all import PermutationGroup, matrix, vector

    package = _read_certificate(
        _PROPER_PLANE_CERTIFICATE, _PROPER_PLANE_CERTIFICATE_SHA256
    )
    parabolic = _read_certificate(_PARABOLIC_CERTIFICATE, _PARABOLIC_CERTIFICATE_SHA256)
    assert package["schema"] == "coble-proper-plane-stabilizer-finite-cosets-v1"
    assert parabolic["schema"] == "coble-complete-integral-plane-parabolic-v1"
    assert parabolic["generator_count"] == len(parabolic["generators_standard"])
    gram = matrix(SageZZ, package["standard_gram"])
    assert matrix(SageZZ, _standard_gram(lattice)) == 2 * gram

    def pairing(left, right):
        return int(left * gram * right)

    def residue(mask):
        return vector(SageZZ, [(mask >> position) & 1 for position in range(11)])

    def permutation(action):
        images = [positions[_mask(action * residue(value))] for value in singular]
        assert len(set(images)) == len(singular)
        return images

    singular = [
        value
        for value in range(1, 1 << 11)
        if pairing(residue(value), residue(value)) % 4 == 0
    ]
    assert len(singular) == 527
    positions = {value: position + 1 for position, value in enumerate(singular)}

    stabilizer_matrices = tuple(
        matrix(SageZZ, rows) for rows in parabolic["generators_standard"]
    )
    assert len(stabilizer_matrices) == parabolic["generator_count"]
    for action in stabilizer_matrices:
        assert action.transpose() * gram * action == gram
    stabilizer_permutations = tuple(
        permutation(action) for action in stabilizer_matrices
    )
    stabilizer_group = PermutationGroup(stabilizer_permutations, canonicalize=False)
    assert int(stabilizer_group.order()) == package["integral_plane_image_order"]

    roots = tuple(
        vector(SageZZ, root) for root in package["integral_reflection_roots_standard"]
    )
    reflection_matrices = tuple(
        _reflection_matrix(gram, root, SageZZ) for root in roots
    )
    reflection_permutations = tuple(
        permutation(action) for action in reflection_matrices
    )
    finite_group = PermutationGroup(reflection_permutations, canonicalize=False)
    assert int(finite_group.order()) == package["ambient_order"]
    finite_stabilizer = PermutationGroup(
        package["finite_plane_stabilizer_generators_on_singular_classes"],
        canonicalize=False,
    )
    assert int(finite_stabilizer.order()) == package["finite_plane_stabilizer_order"]
    assert int(finite_group.order()) // int(finite_stabilizer.order()) == len(
        package["finite_plane_transports"]
    )

    base_vectors = tuple(
        tuple(vector(SageZZ, coefficients) for coefficients in basis)
        for basis in package["integral_plane_representatives_standard"]
    )
    assert len(base_vectors) == len(
        package["coset_words_in_finite_plane_stabilizer_generators"]
    )
    for left, right in base_vectors:
        assert pairing(left, left) == pairing(left, right) == pairing(right, right) == 0
    base_planes = tuple(
        lattice.subobject_on(tuple(_standard_vector(lattice, basis) for basis in plane))
        for plane in package["integral_plane_representatives_standard"]
    )
    for plane in base_planes:
        assert plane.module_rank() == 2
        assert plane.is_primitive() is True
        assert plane.gram_tensor() == plane.gram_tensor().parent().zero()

    first, second = base_vectors[0]
    seed_matrices = [matrix.identity(SageZZ, 11)]
    for left, right in base_vectors[1:]:
        difference = first - left
        assert all(int(entry) % 2 == 0 for entry in difference)
        action = _reflection_matrix(gram, difference / 2, SageZZ)
        assert action * first == left and action * second == right
        assert action.transpose() * gram * action == gram
        seed_matrices.append(action)
    seed_matrices = tuple(seed_matrices)
    seed_permutations = tuple(permutation(action) for action in seed_matrices)
    seed_elements = tuple(finite_group(action) for action in seed_permutations)
    for position, left in enumerate(seed_elements):
        for right in seed_elements[:position]:
            assert left * right.inverse() not in stabilizer_group, (
                f"seed {position} and an earlier seed lie in the same right coset of the "
                "integral plane stabilizer image"
            )

    def finite_plane(left, right):
        return tuple(sorted((_mask(left), _mask(right), _mask(left + right))))

    base_finite_plane = finite_plane(first, second)
    assert all(finite_plane(*basis) == base_finite_plane for basis in base_vectors)
    singular_positions = {value: position for position, value in enumerate(singular)}

    def apply_permutation(images, plane):
        return tuple(
            sorted(singular[images[singular_positions[value]] - 1] for value in plane)
        )

    seen_planes = set()
    for row in package["finite_plane_transports"]:
        plane = base_finite_plane
        for letter in row["word_from_base"]:
            plane = apply_permutation(reflection_permutations[letter], plane)
        assert plane not in seen_planes, (
            f"finite transport row {len(seen_planes)} repeats the plane {plane}"
        )
        seen_planes.add(plane)
    assert len(seen_planes) == len(package["finite_plane_transports"])
    assert len(seen_planes) * len(seed_elements) == (
        int(finite_group.order()) // int(stabilizer_group.order())
    )

    diagonal_base = tuple(package["base_finite_plane_masks"])
    diagonal_singular = tuple(package["singular_masks_diagonal"])
    diagonal_positions = {
        value: position for position, value in enumerate(diagonal_singular)
    }
    diagonal_permutations = package[
        "finite_plane_stabilizer_generators_on_singular_classes"
    ]
    for images in diagonal_permutations:
        moved = tuple(
            sorted(
                diagonal_singular[images[diagonal_positions[value]] - 1]
                for value in diagonal_base
            )
        )
        assert moved == diagonal_base
    star_elements = []
    for word in package["coset_words_in_finite_plane_stabilizer_generators"]:
        value = finite_stabilizer.one()
        for letter in word:
            value = finite_stabilizer.gen(letter) * value
        star_elements.append(value)
    assert len(set(star_elements)) == len(base_vectors)

    spinor_reflection = matrix.identity(SageZZ, 11)
    spinor_reflection[0, 0] = -1
    direct_matrices = (*reflection_matrices, *seed_matrices[1:], spinor_reflection)
    standard_gram = _standard_gram(lattice)
    direct_lifts = tuple(
        _standard_isometry(lattice, action.rows(), standard_gram)
        for action in direct_matrices
    )
    stabilizer_lifts = tuple(
        _standard_isometry(lattice, action.rows(), standard_gram)
        for action in stabilizer_matrices
    )
    from sage_extensions.categories.isotropic_orbits import _span_key

    for action in stabilizer_lifts:
        moved = action.transport_isotropic_object(base_planes[0])
        assert _span_key(moved) == _span_key(base_planes[0])
    seed_lifts = (direct_lifts[0].parent().one(), *direct_lifts[10:17])
    for action, plane in zip(seed_lifts, base_planes, strict=True):
        moved = action.transport_isotropic_object(base_planes[0])
        assert _span_key(moved) == _span_key(plane)

    spinor_reverse = next(
        generator
        for generator in base_planes[0].parabolic_stabilizer_generators()
        if generator.discriminant_morphism().is_one()
        and not lattice.O_plus().preimage_morphism()(generator).is_one()
    )
    assert spinor_reverse.transport_isotropic_object(base_planes[0]) == base_planes[0]

    return {
        "base": base_planes[0],
        "family": stabilizer_lifts,
        "ambient": direct_lifts,
        "roots": direct_lifts[:10],
        "seeds": seed_lifts,
        "roots_matrices": reflection_matrices,
        "seed_matrices": seed_matrices,
        "spinor_reverse": spinor_reverse,
        "finite_transports": tuple(package["finite_plane_transports"]),
        "integral_plane_image_order": int(stabilizer_group.order()),
        "finite_plane_stabilizer_order": int(finite_stabilizer.order()),
    }


def _coble_discriminant_point(lattice):
    r"""The ``A_{U(2)}`` point fixed by the degree-two Coble subgroup."""
    form = lattice.discriminant_group()
    classes = {
        label: lattice.discriminant_class(
            lattice.primitive_dual(lattice.module_generator(label))
        )
        for label in lattice.module_generating_set()
    }
    point = {form.zero()}
    for generator in (classes["ep"], classes["fp"]):
        point |= {element + generator for element in point}
    return frozenset(point)


def _direct_coble_restricted_subgroup(subgroup, quotient):
    r"""Whether ``subgroup`` is the real-spinor-positive degree-two Coble group."""
    from sage_extensions.categories.group.predicate_subgroups import (
        IntersectionSubgroups,
        PreimageSubgroups,
    )

    lattice = quotient.lattice
    if not lattice._presents_the_coble_form():
        return False
    ambient = lattice.Aut()
    if subgroup not in IntersectionSubgroups(ambient):
        return False
    point = _coble_discriminant_point(lattice)
    full = ambient.discriminant_point_stabilizer(point)
    expected_full_morphism = full.preimage_morphism()
    expected_target_order = full.target_subgroup().cardinality()
    positive = lattice.O_plus()
    expected_positive_morphism = positive.preimage_morphism()

    def is_full(component):
        if component not in PreimageSubgroups(ambient):
            return False
        target = component.target_subgroup()
        return (
            component.preimage_morphism() == expected_full_morphism
            and target.cardinality() == expected_target_order
            and all(
                frozenset(generator(class_) for class_ in point) == point
                for generator in target.group_generators()
            )
        )

    def is_positive(component):
        return (
            component in PreimageSubgroups(ambient)
            and component.preimage_morphism() == expected_positive_morphism
            and component.target_subgroup().cardinality() == 1
        )

    components = tuple(subgroup.intersected_subgroups())
    return (
        len(components) == 2
        and any(is_full(component) for component in components)
        and any(is_positive(component) for component in components)
    )


def _direct_character_lifts(lattice):
    return _proper_plane_data(lattice)["ambient"]


def _direct_plane_section_cardinality(lattice):
    r"""The cardinality of the proved direct right-coset section."""
    data = _proper_plane_data(lattice)
    return len(data["finite_transports"]) * len(data["seed_matrices"])


def _raw_direct_plane_transport_at(lattice, position):
    r"""Return one unnormalized direct-section lift by its right-coset position."""
    from sage.all import ZZ as SageZZ
    from sage.all import matrix

    data = _proper_plane_data(lattice)
    assert 0 <= position < _direct_plane_section_cardinality(lattice)
    seed_matrices = data["seed_matrices"]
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
    return splitting, image * seed_image, spelling + seed_letters


def _direct_plane_transport_at(lattice, position):
    r"""Return the real-spinor-positive lift at one direct-section position."""
    data = _proper_plane_data(lattice)
    splitting, image, letters = _raw_direct_plane_transport_at(lattice, position)
    flip = None
    if not lattice.O_plus().preimage_morphism()(splitting).is_one():
        flip = data["spinor_reverse"]
        splitting = splitting * flip
    assert lattice.O_plus().preimage_morphism()(splitting).is_one()
    assert splitting.discriminant_morphism() == image
    return splitting, image, letters, flip


def _direct_plane_split(lattice, *, resume_after=0):
    r"""The base plane, its full integral stabilizer and the direct coset section."""
    data = _proper_plane_data(lattice)
    transports = (
        _direct_plane_transport_at(lattice, position)
        for position in range(resume_after, _direct_plane_section_cardinality(lattice))
    )
    return data["base"], data["family"], transports


class Coble:
    @staticmethod
    def isotropic_vectors():
        Tco = NamedLattices.Tco
        b = _named_generators(Tco)
        h, ep, fp = b["h"], b["ep"], b["fp"]
        a = {i: b[f"a{i}"] for i in range(1, 9)}
        vectors = {
            "w1": ep,
            "w2": fp,
            "w3": 2 * h + a[1] + a[2],
            "w4": ep + fp + a[1],
            "w5": 2 * h - fp - a[1] - a[6] - a[7] - a[8],
            "w6": 8 * ep + fp + a[4] - 2 * a[5] - a[8],
            "w7": 2 * h + ep - a[1] - a[2],
            "w8": 2 * h + ep - a[2] - a[3],
            "w9": 2 * h - a[1] + a[2] - a[3],
            "w10": 2 * ep + fp - a[1] - a[8],
            "w11": 5 * ep + fp + a[2] + 2 * a[3],
            "w12": 2 * h + a[1] - a[4],
            "w13": 2 * h + a[2] - a[5],
            "w14": 2 * h + a[3] - a[6],
            "w15": 2 * h + a[4] - a[7],
            "w16": 2 * h + a[5] - a[8],
            "w17": 2 * h - a[6] - a[8],
        }
        assert len(vectors) == 17
        assert all(vector.q() == 0 for vector in vectors.values())
        return vectors

    @staticmethod
    def isotropic_vectors_in_TEn():
        return {
            name: Embeddings.TCo_into_TEn(vector)
            for name, vector in Coble.isotropic_vectors().items()
        }

    @staticmethod
    def isotropic_vectors_in_TdP():
        return {
            name: Embeddings.TEn_into_TdP(vector)
            for name, vector in Coble.isotropic_vectors_in_TEn().items()
        }

    @staticmethod
    def rank_ten_coxeter_roots():

        lattice = NamedLattices.U_2
        for _ in range(8):
            lattice = lattice + NamedLattices.Z.twist(-2)
        generators = tuple(lattice.module_generators())
        rows = (
            (0, 0, 1, 0, 0, 0, 0, 0, -1, 0),
            (0, 0, 0, -1, 0, 0, 0, 0, 0, -1),
            (2, 1, 1, -1, 0, 0, -1, -1, 1, 1),
            (0, 0, -1, 0, 0, 0, 0, -1, 0, 0),
            (0, 0, 0, 0, 0, 1, 0, 0, 0, 0),
            (0, 0, 0, 0, -1, 0, 0, 1, 0, 0),
            (0, 0, 0, 1, 0, 0, 0, 0, 1, 0),
            (-2, -1, -1, 1, 1, 0, 0, 1, -1, -1),
            (-2, -1, -1, 0, 1, -1, 1, 1, -1, 0),
            (-1, 0, 0, 0, 0, 0, 1, 0, 0, 0),
            (-2, -2, -1, 1, 1, 0, 2, 1, -1, -1),
        )
        roots = tuple(
            sum(
                (
                    coefficient * generator
                    for coefficient, generator in zip(row, generators, strict=True)
                ),
                lattice.zero(),
            )
            for row in rows
        )
        assert all(root.q() in (-2, -4) for root in roots)
        return lattice, roots

    @staticmethod
    def kernel_generators(lattice):
        r"""Return the certified ordinary integral generators of the discriminant kernel of ``lattice``.

        ``lattice`` is \(T_{\mathrm{Co}} = \langle 2\rangle \oplus U(2) \oplus
        E_8(-2)\) presented in the standard basis, which the caller establishes
        by comparing its Gram matrix (:meth:`Lattices._presents_the_coble_form`).
        The returned isometries generate
        \(\widetilde O(T_{\mathrm{Co}}) = \ker(O(T_{\mathrm{Co}}) \to
        O(A_{T_{\mathrm{Co}}}))\) as an ordinary group --- the completeness
        statement of ``thm:coble-fifty-six-ordinary-full-kernel-generation`` in
        `dzackgarza/research` --- and this call certifies of each one what a
        single element decides: that it preserves the Gram matrix of ``lattice``
        (an integral isometry), and that it is the identity modulo two, which is
        trivial action on the discriminant group here because
        \(T_{\mathrm{Co}} = 2L^{\#}\) identifies \(A_L\) with \(L/2L\).
        """
        ring = lattice.base_ring()
        labels = tuple(lattice.module_generating_set())
        gram = tuple(
            tuple(
                int(
                    lattice.b(
                        lattice.module_generator(left), lattice.module_generator(right)
                    )
                )
                for right in labels
            )
            for left in labels
        )
        order = len(gram)
        isometries = lattice.O()
        family = []
        for matrix in _kernel_generator_matrices():
            assert _preserves_the_gram(gram, matrix), (
                f"the retained kernel generator {matrix} does not satisfy M^T G M = G for "
                f"the Gram matrix of {lattice}: it is not an isometry of this lattice"
            )
            assert all(
                int(matrix[left][right]) % 2 == int(left == right)
                for left in range(order)
                for right in range(order)
            ), (
                f"the retained kernel generator {matrix} is not the identity modulo two, so "
                f"it does not act trivially on the discriminant group of {lattice}"
            )
            family.append(
                isometries(
                    {
                        label: lattice.linear_combination(
                            {
                                labels[right]: ring(int(matrix[right][left]))
                                for right in range(order)
                            }
                        )
                        for left, label in enumerate(labels)
                    }
                )
            )
        return tuple(family)

    @staticmethod
    def rank_ten_diagram():
        _lattice, roots = Coble.rank_ten_coxeter_roots()
        return CoxeterDiagrams().from_roots(
            finite_indexed_family_from_values(None, roots),
            names=finite_ordered_set(
                tuple(f"r{i + 1}" for i, _root in enumerate(roots))
            ),
        )


__all__ = ["Coble"]
