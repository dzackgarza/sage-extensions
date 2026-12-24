r"""Form-preserving morphisms, embeddings, and isometries of lattices."""

from __future__ import annotations

from itertools import product
from typing import TYPE_CHECKING

from sage.categories.map import Map
from sage.groups.matrix_gps.finitely_generated import MatrixGroup
from sage.categories.morphism import Morphism
from sage.matrix.constructor import matrix as engine_matrix
from sage.libs.pari import pari
from sage.matrix.special import identity_matrix
from sage.misc.cachefunc import cached_function, cached_method
from sage.misc.mrange import cantor_product as _engine_cantor_product
from sage.quadratic_forms.binary_qf import BinaryQF
from sage.rings.integer_ring import ZZ as SageZZ
from sage.structure.element import parent as element_parent

import sage_extensions.categories.lattice_engines as lattice_engines
from sage_extensions.categories.abstract_categories.cat import Cat
from sage_extensions.categories.functors.core import Functor
from sage.misc.lazy_attribute import lazy_attribute

from sage_extensions.categories.abstract_categories.arrow_categories import (
    CoreMor,
    CosliceCategory,
    _CoreCategory,
)
from sage_extensions.categories.abstract_categories.mor_categories import (
    CategoricalMor,
    _distinct_supercategories,
    _category_accepts_morphism,
)
from sage_extensions.categories.group.cyclic_subgroups import CyclicGroups
from sage_extensions.categories.group.groups import (
    OwnedFiniteGroups,
    OwnedGroups,
    _named_by_its_own_words,
)
from sage_extensions.categories.group.predicate_subgroups import (
    IntersectionSubgroups,
    PredicateSubgroups,
    StabilizerSubgroups,
    _fix_selected_generating_morphism,
)
from sage_extensions.categories.isotropic_orbits import (
    _primitive_isotropic_vector_orbit_decomposition,
    _isotropic_equivalence_witness,
    _isotropic_orbit_representatives,
    _isotropic_stabilizer_generators,
)
from sage_extensions.categories.definite_lattices import (
    indecomposable_summand_bases,
)
from sage_extensions.categories.modules.framed.formed.torsion_form_modules import (
    _torsion_form_isometry,
)
from sage_extensions.categories.abstract_categories.mor_foundation import (
    CategoricalArrow,
    _refuse_foreign_arrow,
)
from sage_extensions.categories.modules.framed.formed.form_modules import (
    FormedModuleMorphism,
    _represented_value_module,
)
from sage_extensions.categories.modules.pure.modules import (
    MatrixSpaces,
    Modules,
    ModulesOverIntegralDomains,
    _engine_matrix,
    _morphism_from_engine_matrix,
)
from sage_extensions.categories.rings.ring_foundation import (
    OwnedFields,
    _linear_algebra_ring,
    _own_ring,
    _owned_engine_element,
    _owned_integers,
    _owned_rationals,
)
from sage_extensions.categories.rings.ring_foundation import _engine_ring
from sage_extensions.categories.sets.cardinals import aleph, cardinal
from sage_extensions.categories.sets.finite_ordered_sets import (
    FiniteOrderedSets,
    OrderedEnumeratedSets,
    finite_ordered_set,
)
from sage_extensions.categories.sets.set_categories import EnumeratedSets, NN, Sets
from sage_extensions.logic import AtomicProposition, conjunction
from sage_extensions.validation import validator
from sage_extensions.tensors.tensor import (
    _engine_binary_form_pullback,
    _engine_column_matrix_from_row_action,
    _engine_coisotropic_witt_extension,
    _engine_component_matrix,
    _engine_row_action_matrix,
    tensor,
)
from sage_extensions.categories.abstract_categories.mor_foundation import object_level
from sage_extensions.utilities import _instance_address_registry, _weak_address_registry

if TYPE_CHECKING:
    from sage_extensions.categories.lattices import Lattices


def _pointed_marking(lattice, vector):
    r"""Return the coslice category and marked lattice ``<q(v)> -> L``."""
    from sage_extensions.categories.lattices import Lattices

    lattices = Lattices(lattice.base_ring())
    source = lattices([[lattice.q(vector)]])
    category = lattices.CosliceUnder(source)
    arrow = source.Mor(lattice)(lambda _label: vector)
    return category, category.object(arrow)


def _kneser_neighbour_gram(gram, coordinates):
    r"""Return the Gram matrix of the Kneser 2-neighbour ``K_w + Z(w/2)``.

    The construction is the one of Conway--Sloane, *Sphere Packings, Lattices
    and Groups*, 3rd ed.: Preface to the Third Edition,
    Notes on Chapter 17, section ``Neighbours``, printed p. lv ([Kne4],
    [Ven2], [Wan96]).  For ``w`` in a unimodular ``L`` with ``1/2 w`` not in
    ``L`` and ``w . w`` in ``4Z``, the neighbor ``L'' = L_w + Z(w/2)`` is
    unimodular, all unimodular neighbors of ``L`` arise in this way, and
    ``L''`` is even exactly when ``w . w`` lies in ``8Z``.

    ``K_w = {x in K : x . w even}`` is ``Z(2v) + ker(a)`` for ``a`` the
    pairing vector of ``w`` and ``a . v = 1``.  With ``c = s B`` on that
    basis and ``r = s mod 2``, ``K'`` has B-coordinates
    ``Z^16 + Z(s/2) = (1/2)(2Z^16 + Z r)``: half the echelon basis of the
    row span of the ``2e_i`` and ``r``.
    """
    from math import gcd

    from sage.modules.free_module_element import vector as engine_vector
    from sage.rings.rational_field import QQ as SageQQ

    pairings = gram * coordinates
    divisibility = gcd(*(int(entry) for entry in pairings))
    if divisibility != 1:
        raise ValueError(
            f"the neighbour needs a divisibility-one vector, but w has divisibility {divisibility}"
        )
    solution = engine_matrix(SageZZ, [list(pairings)]).solve_right(
        engine_vector(SageZZ, [1])
    )
    kernel = engine_matrix(SageZZ, [list(pairings)]).right_kernel().basis()
    basis = engine_matrix(
        SageZZ, [list(SageZZ(2) * solution)] + [list(k) for k in kernel]
    )
    if basis.rank() != basis.nrows() or abs(int(basis.det())) != 2:
        raise ValueError("the even-pairing sublattice K_w is degenerate")
    coordinates_of_w = basis.solve_left(coordinates)
    if coordinates_of_w * basis != coordinates or not all(
        coefficient in SageZZ for coefficient in coordinates_of_w
    ):
        raise ValueError("w does not lie in the even-pairing sublattice K_w")
    residue = engine_vector(
        SageZZ, [int(coefficient) % 2 for coefficient in coordinates_of_w]
    )
    if residue == 0:
        raise ValueError("w lies in 2K_w: no neighbour")
    doubled = engine_matrix(
        SageZZ,
        [
            list(
                SageZZ(2)
                * engine_vector(
                    SageZZ,
                    [SageZZ(1) if i == j else SageZZ(0) for j in range(len(residue))],
                )
            )
            for i in range(len(residue))
        ]
        + [list(residue)],
    )
    echelon = doubled.echelon_form()
    rows = [
        echelon.row(index)
        for index in range(echelon.nrows())
        if echelon.row(index) != 0
    ]
    if len(rows) != len(residue):
        raise ValueError("the doubled lattice is degenerate")
    half = engine_matrix(
        SageQQ, [[SageQQ(coefficient) / 2 for coefficient in row] for row in rows]
    )
    prime = half * basis.change_ring(SageQQ)
    return prime * gram.change_ring(SageQQ) * prime.transpose()


def _primitive_isotropic_subobject_or_none(lattice, embedded):
    r"""Return the primitive totally isotropic subobject spanned by ``embedded``, or ``None``.

    An embedding whose image is neither primitive nor totally isotropic spans
    no such subobject, and the parabolic's own vector decisions are stated for
    one; the stabilizer then retains no vector decision instead of receiving
    one about a different object.
    """
    if not embedded:
        return None
    subobject = lattice.subobject_on(embedded)
    if subobject.is_primitive() is not True:
        return None
    zero = lattice.base_ring().zero()
    image = subobject.embedded_module_generators()
    labels = tuple(subobject.module_generating_set())
    if any(
        lattice.b(image[left], image[right]) != zero
        for left in labels
        for right in labels
    ):
        return None
    return lattice.primitive_isotropic_subobject(*embedded)


def _primitive_pointed_classes(lattice, square):
    r"""Return primitive vector classes of square ``square`` through the frozen marked API."""
    from sage_extensions.categories.lattices import Lattices
    from sage_indefinite_port.indefinite.marked_lattices import (
        primitive_marking_classes,
    )

    lattices = Lattices(lattice.base_ring())
    source = lattices([[square]])
    category = lattices.CosliceUnder(source)
    classes = primitive_marking_classes(category, source, lattice)
    label = next(iter(source.module_generating_set()))
    return tuple(marked.arrow()(source.module_generator(label)) for marked in classes)


def _degenerate_null_orbits(lattice, content):
    r"""Return the square-zero orbits of a degenerate lattice, indexed lazily.

    Without ``content`` the zero vector comes first, followed by the pairs
    ``(c, p)`` of a content and a primitive class on successive antidiagonals.
    """
    from itertools import islice

    from sage_indefinite_port.indefinite.marked_lattices import DegenerateNullClasses

    classes = DegenerateNullClasses(lattice)
    ring = lattice.base_ring()

    def primitive(position):
        return next(islice(iter(classes), position, None))

    if classes.is_finite():
        primitive_vector = primitive(0)
        if content is not None:
            return finite_ordered_set(
                (lattice.scalar_multiple(ring(int(content)), primitive_vector),)
            )
        return OrderedEnumeratedSets()(
            NN,
            lambda index: lattice.scalar_multiple(ring(int(index)), primitive_vector),
            index_of=lambda vector: (
                NN(int(vector.content()))
                if vector != lattice.zero()
                and vector.primitive_part() == primitive_vector
                else NN(0)
                if vector == lattice.zero()
                else None
            ),
            description=lambda: f"Square-zero orbit representatives of {lattice}",
        )
    if content is not None:
        selected = ring(int(content))
        return OrderedEnumeratedSets()(
            NN,
            lambda index: lattice.scalar_multiple(selected, primitive(int(index))),
            index_of=lambda vector: (
                None
                if vector == lattice.zero() or vector.content() != selected
                else (lambda position: None if position is None else NN(position))(
                    classes.index_of(vector.primitive_part())
                )
            ),
            description=lambda: (
                f"Square-zero orbit representatives of content {content} of {lattice}"
            ),
        )

    def element_at(index):
        position = int(index)
        if position == 0:
            return lattice.zero()
        diagonal = 0
        remaining = position - 1
        while remaining > diagonal:
            remaining -= diagonal + 1
            diagonal += 1
        return lattice.scalar_multiple(
            ring(remaining + 1), primitive(diagonal - remaining)
        )

    def index_of(vector):
        if element_parent(vector) is not lattice or vector.q() != ring.zero():
            return None
        if vector == lattice.zero():
            return NN(0)
        scale = int(vector.content())
        position = classes.index_of(vector.primitive_part())
        if position is None:
            return None
        diagonal = scale - 1 + position
        return NN(diagonal * (diagonal + 1) // 2 + scale)

    return OrderedEnumeratedSets()(
        NN,
        element_at,
        index_of=index_of,
        description=lambda: f"Square-zero orbit representatives of {lattice}",
    )


def _framing_tuple(element):
    r"""Return ordered framing coefficients only at a private engine boundary."""
    parent = element.parent()
    coordinates = element.to_vector()
    return tuple(coordinates(label) for label in parent.module_generating_set())


def _module_matrix(morphism):
    r"""Return the finite-free underlying module Mor element for computation."""
    return morphism._framed_coordinate_morphism()


def _binary_form_from_gram(gram):
    r"""Return the integral binary quadratic form ``x |-> gram(x, x)``."""
    return BinaryQF(
        SageZZ(gram[0, 0]),
        SageZZ(2 * gram[0, 1]),
        SageZZ(gram[1, 1]),
    )


def _proper_reduced_binary_equivalence_matrix(source, target):
    r"""Return ``M in SL_2(ZZ)`` with ``M^* source = target``, or ``None``.

    Both forms are reduced indefinite forms of the same non-square
    discriminant.  Sage supplies their proper reduced cycle.  Consecutive
    forms differ alternately by a ``_Rho`` step and its conjugate by
    ``diag(1,-1)``; the step pulling one back to the next is respectively
    ``[[0,-1],[1,s]]`` and ``[[0,1],[-1,s]]``.  Recovering ``s`` from the two
    consecutive exact forms avoids reproducing the reduction algorithm, and the
    steps compose as matrices because pullback is contravariant.
    """
    identity = engine_matrix(SageZZ, ((1, 0), (0, 1)))
    cycle = tuple(source.cycle(proper=True))
    match target in cycle:
        case False:
            return None
    target_position = cycle.index(target)
    transformation = identity
    for position in range(target_position):
        current = cycle[position]
        following = cycle[position + 1]
        denominator = SageZZ(2) * SageZZ(current[2])
        if denominator == 0:
            raise ArithmeticError(
                f"the reduced indefinite binary form {current} in the proper cycle of {source} "
                f"has c = 0, which is impossible for non-square discriminant {source.discriminant()}"
            )
        numerator = SageZZ(following[1]) + SageZZ(current[1])
        candidates = []
        for sign in (SageZZ.one(), -SageZZ.one()):
            signed_numerator = sign * numerator
            step_parameter = signed_numerator // denominator
            if denominator * step_parameter != signed_numerator:
                continue
            if sign == SageZZ.one():
                step = engine_matrix(
                    SageZZ,
                    ((0, -1), (1, step_parameter)),
                )
            else:
                step = engine_matrix(
                    SageZZ,
                    ((0, 1), (-1, step_parameter)),
                )
            if _engine_binary_form_pullback(current, step) == following:
                candidates.append(step)
        if not candidates:
            raise ArithmeticError(
                f"no matrix [[0,-1],[1,s]] or [[0,1],[-1,s]] in SL_2(ZZ) carries the reduced binary form {current} to the next form {following} of its proper cycle"
            )
        step = candidates[0]
        transformation = transformation * step
    return transformation


def _rho_step_matrix(current, following):
    r"""Return the exact ``SL_2(ZZ)`` matrix pulling ``current`` back to ``following=current._Rho()``."""
    denominator = SageZZ(2) * SageZZ(current[2])
    if denominator == 0:
        raise ArithmeticError(
            f"the reduction step Rho is undefined on the binary form {current}: its c-coefficient is 0"
        )
    numerator = SageZZ(following[1]) + SageZZ(current[1])
    step_parameter = numerator // denominator
    if denominator * step_parameter != numerator:
        raise ArithmeticError(
            f"the reduction step from the binary form {current} to {following} has non-integral parameter {numerator}/{denominator}, so it is not in SL_2(ZZ)"
        )
    return engine_matrix(
        SageZZ,
        ((0, -1), (1, step_parameter)),
    )


def _split_binary_reduction_to_zero_c(form):
    r"""Reduce a split indefinite binary form to ``c=0`` and retain the change of variables."""
    reduced, transformation = form.reduced_form(
        transformation=True,
        algorithm="sage",
    )
    current = reduced
    while current[2] != 0:
        following = current._Rho()
        transformation = transformation * _rho_step_matrix(current, following)
        current = following
    return current, transformation


def _proper_split_binary_equivalence_matrix(source, target):
    r"""Return ``M in SL_2(ZZ)`` with ``M^* source = target`` for split indefinite forms."""
    source_reduced, source_reduction = _split_binary_reduction_to_zero_c(source)
    target_reduced, target_reduction = _split_binary_reduction_to_zero_c(target)
    if source_reduced[1] != target_reduced[1]:
        return None
    b = SageZZ(source_reduced[1])
    if b == 0:
        raise ArithmeticError(
            f"the reduced form {source_reduced} of the split indefinite binary form {source} has b = c = 0, so its discriminant is 0 and the form is not indefinite"
        )
    difference = SageZZ(target_reduced[0]) - SageZZ(source_reduced[0])
    shear_parameter = difference // b
    if b * shear_parameter != difference:
        return None
    shear = engine_matrix(
        SageZZ,
        ((1, 0), (shear_parameter, 1)),
    )
    return source_reduction * shear * target_reduction.inverse()


def _binary_indefinite_isometry_matrix(domain_gram, codomain_gram):
    r"""Return a binary indefinite isometry matrix, or ``False`` when there is none.

    A returned matrix ``P`` pulls the codomain form back to the domain form,
    ``P^* codomain_gram = domain_gram``.  It is an engine answer: the
    isometry built from it is checked by its own form-square validator
    (`OWN-22`).  The non-square-discriminant classification is complete by binary reduction
    cycles.  For square discriminant, Sage's split reduction terminates at a
    form ``a*x^2+b*x*y``; Conway--Sloane's criterion is then constructive via
    an integral shear, with one fixed determinant-minus-one twist handling the
    improper-equivalence case.
    """
    domain_form = _binary_form_from_gram(domain_gram)
    codomain_form = _binary_form_from_gram(codomain_gram)
    if domain_form.discriminant() != codomain_form.discriminant():
        return False
    if domain_form.discriminant().is_square():
        transformation = _proper_split_binary_equivalence_matrix(
            codomain_form,
            domain_form,
        )
        if transformation is None:
            improper_twist = engine_matrix(SageZZ, ((-1, 0), (0, 1)))
            twisted_codomain = _engine_binary_form_pullback(
                codomain_form, improper_twist
            )
            proper_after_twist = _proper_split_binary_equivalence_matrix(
                twisted_codomain,
                domain_form,
            )
            if proper_after_twist is None:
                return False
            transformation = improper_twist * proper_after_twist
        return transformation
    domain_reduced, domain_reduction = domain_form.reduced_form(
        transformation=True,
        algorithm="sage",
    )
    codomain_reduced, codomain_reduction = codomain_form.reduced_form(
        transformation=True,
        algorithm="sage",
    )
    reduced_transport = _proper_reduced_binary_equivalence_matrix(
        codomain_reduced,
        domain_reduced,
    )
    if reduced_transport is None:
        swap = engine_matrix(SageZZ, ((0, 1), (1, 0)))
        swapped = _engine_binary_form_pullback(codomain_reduced, swap)
        proper_after_swap = _proper_reduced_binary_equivalence_matrix(
            swapped,
            domain_reduced,
        )
        if proper_after_swap is None:
            return False
        reduced_transport = swap * proper_after_swap
    transformation = codomain_reduction * reduced_transport * domain_reduction.inverse()
    if transformation.base_ring() is not SageZZ:
        transformation = transformation.change_ring(SageZZ)
    return transformation


def _tensor_view(morphism):

    return tensor.from_morphism(morphism.module_morphism())


def _rational_spinor_norm_representative(isometry):
    r"""Return \(b(v_1,v_1)\cdots b(v_m,v_m)\) for an automorphism \(s_{v_1}\cdots s_{v_m}\) of a space over \(\mathbb Q\).

    The private computation behind ``Lattices.spinor_norm``: a representative
    of the spinor norm of the form \(b\) (O'Meara, *Introduction to Quadratic
    Forms*, §55), with the whole square class and not only its sign, computed
    as the discriminant of the Wall form of the isometry by GAP
    (``_gap_rational_spinor_norm_class``).  The owning morphism applies its
    multiplier.
    """
    space = isometry.domain()
    value = lattice_engines._gap_rational_spinor_norm_class(
        space.gram_tensor(),
        isometry,
    )
    return _owned_engine_element(space.base_ring(), value)


def _number_field_spinor_norm_representative(isometry):
    r"""Return the untwisted spinor-norm representative of an automorphism over an owned number field."""
    space = isometry.domain()
    field = space.base_ring()
    return lattice_engines._oscar_lattices.number_field_spinor_norm_class(
        field,
        space.gram_tensor(),
        isometry,
    )


def _labelled_generator_images(domain, images):
    r"""Read the keys of a generator-image mapping as labels of ``domain``'s framing.

    Lattice framings may use formal symbols even though ``module_generator(i)``
    deliberately accepts the integer position ``i``.  A key that is neither a
    label nor an element of ``domain`` is that position in the framing's
    enumeration.  Generator elements remain generator elements for the generic
    module-morphism layer to resolve against the framing.
    """
    labels = domain.module_generating_set()
    return {
        (
            key
            if element_parent(key) is domain
            else labels(key)
            if key in labels
            else labels[int(key)]
        ): value
        for key, value in images.items()
    }


def _discriminant_mask_image(matrix, mask):
    r"""The mask of the image of ``mask`` under the ``F_2`` matrix ``matrix``.

    ``matrix`` holds the images of the basis masks, so the image of a sum of
    basis classes is the exclusive-or of their images.
    """
    image = 0
    remaining = mask
    while remaining:
        low = remaining & -remaining
        image ^= matrix[low.bit_length() - 1]
        remaining ^= low
    return image


class _DiscriminantF2Model:
    r"""The discriminant form of a 2-elementary even lattice as a quadratic space over ``F_2``.

    A finite abelian group of exponent 2 is an ``F_2``-vector space, and on it
    ``q`` takes exactly the two values of ``Q/2Z``.  So the pair
    ``(A_L, q)`` of a 2-elementary even lattice is a quadratic space over
    ``F_2``, every orthogonal automorphism of it is an ``F_2`` matrix, and
    every subspace is a set of bit masks.

    The model reads the owned form once: a basis of ``A_L`` over ``F_2`` with
    the coordinate mask of every class, and the ``q`` value of every class.
    Everything afterwards is integer arithmetic on masks.  That is the point:
    the owned discriminant-form operations cost milliseconds each, while an
    orbit search over the ``|O(q)|``-cosets of a subgroup evaluates one
    action per letter per point.

    The basis is built by closing the span of the classes of order two, so a
    form that is not 2-elementary raises instead of returning a model with
    missing classes.
    """

    def __init__(self, form) -> None:
        zero = form.zero()
        elements = tuple(form.elements())
        masks = {zero: 0}
        basis = []
        while len(masks) < len(elements):
            for point in elements:
                if point in masks:
                    continue
                masks.update(
                    {
                        vector + point: mask | (1 << len(basis))
                        for vector, mask in masks.items()
                    }
                )
                basis.append(point)
                break
            else:
                raise ArithmeticError(
                    f"the discriminant form {form} is not 2-elementary: the classes of order two "
                    f"span {len(masks)} of its {len(elements)} classes, so it has no F_2 model whose "
                    "matrices are the orthogonal automorphisms"
                )
        self._form = form
        self._basis = tuple(basis)
        self._masks = masks
        classes = [None] * len(masks)
        for point, mask in masks.items():
            classes[mask] = point
        self._classes = tuple(classes)
        self._quadratic_zero = form.q(zero)

    @property
    def form(self):
        r"""The discriminant form this model reads."""
        return self._form

    def dimension(self) -> int:
        r"""The dimension of ``A_L`` over ``F_2``."""
        return len(self._basis)

    def cardinality(self) -> int:
        r"""The number of classes of ``A_L``."""
        return len(self._classes)

    @cached_method
    def quadratic_values(self):
        r"""The ``q`` value ``0`` or ``1`` of each class, indexed by bit mask."""
        return tuple(
            0 if self._form.q(point) == self._quadratic_zero else 1
            for point in self._classes
        )

    def coordinates(self, point):
        r"""The coordinate masks of a finite set of classes, sorted."""
        return tuple(sorted(self._masks[class_] for class_ in point))

    def point(self, masks):
        r"""The set of classes at the given bit masks, as a finite set."""
        return frozenset(self._classes[mask] for mask in masks)

    def matrix_of(self, automorphism):
        r"""The ``F_2`` matrix of an automorphism of ``A_L``, as its images of the basis."""
        return tuple(self._masks[automorphism(class_)] for class_ in self._basis)

    def permutation_of(self, automorphism):
        r"""The permutation of the classes of ``A_L`` an automorphism induces, indexed by mask."""
        matrix = self.matrix_of(automorphism)
        return tuple(
            _discriminant_mask_image(matrix, mask) for mask in range(len(self._classes))
        )

    def orbit_of(self, masks, permutations):
        r"""The orbit of the subspace ``masks`` under the given class permutations.

        Breadth first over the supplied permutations, which are the class
        actions of one generating family of the acting group.  The result is
        the complete orbit, in the order the search reached it, and its length
        is the index of the stabilizer of the subspace.  The search terminates
        because the acting group's image in the permutations is finite: the
        hypothesis is the caller's.
        """
        order = [tuple(masks)]
        seen = {tuple(masks)}
        position = 0
        while position < len(order):
            for permutation in permutations:
                image = tuple(sorted(permutation[mask] for mask in order[position]))
                if image not in seen:
                    seen.add(image)
                    order.append(image)
            position += 1
        return tuple(order)


class LatticeMorphismMethods:
    r"""A module morphism preserving the lattice form."""

    if TYPE_CHECKING:

        def domain(self) -> Lattices.ParentMethods: ...
        def codomain(self) -> Lattices.ParentMethods: ...
        def __call__(
            self, element: Lattices.ElementMethods
        ) -> Lattices.ElementMethods: ...

    _derived_construction_parameters = frozenset({"module_morphism", "value_morphism"})

    def _factor_from_generator_preimages(self, target_embedding, preimages):
        r"""Factor a form-preserving map through a lattice embedding.

        Injectivity of the subobject map and preservation of the same form
        give the factor's form equation; a monic source map gives a monic
        factor.  Its selected generator images are computed by the module
        factorization owner, without reconstructing an existing arrow.
        """
        base = self.parent().base_category()
        assert _category_accepts_morphism(
            base, target_embedding.domain(), self.codomain(), target_embedding
        ), f"factorization in {base} needs a lattice subobject map of {base}"
        return self.domain().Mor(target_embedding.domain())(preimages)

    def __init__(self, parent, images, *, elementwise=False) -> None:
        domain = parent.domain()
        codomain = parent.codomain()
        module_mor = domain.module_category().Mor(domain, codomain)
        module_morphism = (
            module_mor.elementwise(images) if elementwise else module_mor(images)
        )
        values = _represented_value_module(domain)
        target_values = _represented_value_module(codomain)
        if target_values is not values:
            raise TypeError(
                f"a lattice morphism {domain} -> {codomain} needs both forms valued in one module, but they take values in {values} and {target_values}"
            )
        super().__init__(
            parent,
            module_morphism,
            values.module_category().Mor(values, values).identity(),
        )

    def __mul__(self, other):
        if not isinstance(other, LatticeMorphismMethods):
            return super().__mul__(other)
        if other.codomain() is not self.domain():
            return NotImplemented
        if getattr(self, "_preamble_lattice_identity", False):
            return other
        if getattr(other, "_preamble_lattice_identity", False):
            return self
        source = other.domain()
        return source.Mor(self.codomain())(
            lambda label: self(other(source.module_generator(label)))
        )


LatticeMorphism = LatticeMorphismMethods


class LatticeEmbeddingMethods:
    r"""A form-preserving monomorphism of lattices."""

    def is_injective(self) -> bool:
        r"""True: membership in the embedding Mor states it (``OWN-22``)."""
        return True

    def _factor_from_generator_preimages(self, target_embedding, preimages):
        base = self.domain().lattice_category()
        assert _category_accepts_morphism(
            base, target_embedding.domain(), self.codomain(), target_embedding
        ), (
            f"factorization of a lattice embedding needs a lattice subobject map of {base}"
        )
        return self.domain().Emb(target_embedding.domain())(preimages)

    @validator
    def validate_injectivity(self) -> None:
        r"""Raise ``ValueError`` unless ``ker(f) = 0`` is established for the underlying linear map."""
        domain = self.domain()
        decision = self.module_morphism().is_injective()
        if decision is False:
            raise ValueError(
                f"{domain} -> {self.codomain()} is not a lattice embedding: its kernel is nonzero"
            )
        if decision is not True:
            raise ValueError(
                f"cannot accept {domain} -> {self.codomain()} as a lattice embedding: its injectivity cannot be decided"
            )

    @validator
    def validate_primitivity(self) -> None:
        r"""Raise ``ValueError`` unless this embedding has torsion-free cokernel."""
        if not self.is_primitive():
            raise ValueError(
                f"the lattice embedding {self} is not primitive: its cokernel has torsion"
            )

    def __mul__(self, other):
        if not isinstance(other, LatticeEmbeddingMethods):
            return super().__mul__(other)
        if other.codomain() is not self.domain():
            return NotImplemented
        source = other.domain()
        return source.Emb(self.codomain())(
            lambda label: self(other(source.module_generator(label)))
        )

    def isotropic_reduction(self):
        r"""Return \(K_I=I^\perp/I\) for this totally isotropic embedding \(\iota:I\hookrightarrow L\).

        \(I\) pairs to zero against \(I^\perp\), so the form of \(L\) descends
        to the quotient.  When \(L\) is nondegenerate of signature \((p,q)\)
        and \(\operatorname{rk}I=k\), the quotient is nondegenerate of
        signature \((p-k,q-k)\).

        The result is a lattice in ``IsotropicReductions``, which keeps the
        embedding, the complement \(I^\perp\), the inclusion
        \(I\hookrightarrow I^\perp\) and the chosen lifts of the quotient
        framing.  The parabolic subgroup of \(O(L)\) stabilizing \(I\), its
        Levi action on \(K_I\) and its unipotent radical are all read off that
        retained data.
        """
        from sage_extensions.categories.lattices import IsotropicReductions

        return IsotropicReductions(self.codomain().base_ring())(self)

    def orthogonal_complement(self):
        r"""Return the orthogonal complement of this embedded lattice.

        For an embedding ``i: S -> L`` of finite-rank integral lattices the
        orthogonal complement is the right kernel of the pairing
        ``S \times L -> ZZ``, ``(s, x) \mapsto b_L(i s, x)``, which is the
        pullback of ``b_L`` along ``(i, 1_L)``.  Computing that kernel from the
        pulled-back tensor is the finite-free realization of the generic
        pairing-morphism kernel.
        """
        source = self.domain()
        target = self.codomain()
        if (
            _engine_ring(source.base_ring()) is not SageZZ
            or _engine_ring(target.base_ring()) is not SageZZ
            or not source.module_rank().is_finite()
            or not target.module_rank().is_finite()
        ):
            return super().orthogonal_complement()

        identity = target.module_category().Mor(target, target).identity()
        pairing = target.gram_tensor().pullback(self, identity)
        kernel_basis = _engine_component_matrix(pairing).right_kernel().basis_matrix()
        target_labels = tuple(target.module_generating_set())
        ring = target.base_ring()
        embedded_basis = tuple(
            target.linear_combination(
                {
                    label: _owned_engine_element(ring, coefficient)
                    for label, coefficient in zip(target_labels, row, strict=True)
                    if coefficient
                }
            )
            for row in kernel_basis.rows()
        )
        return target.subobject_on(embedded_basis)

    def orthogonal_splitting(self):
        r"""Return ``S orthogonal_sum S_perp -> L`` for this summand embedding.

        For ``j:S -> L``, form the kernel ``S_perp`` of the pairing
        ``L -> S.dual_module()``. Assemble ``j`` and the retained kernel
        inclusion using the ambient orthogonal-decomposition construction.
        The first factor is the original ``S``, with its original embedding,
        not an isometric replacement. The result supports inversion and
        retains the module injections and projections of its domain.

        The hypothesis is that these two embeddings give a direct sum over
        the original scalar ring. Over a field, nondegeneracy of ``S``
        suffices; integrally, a unimodular ``S`` suffices. Primitivity alone
        does not suffice integrally. If the assembled module map is not
        invertible over that ring, its inverse computation raises rather
        than replacing the lattice by its rational span. This construction
        neither searches for an embedding nor proves maximality.

        EXAMPLES::

            sage: U = Lattices(ZZ)("U")
            sage: A = Lattices(ZZ)([[2]])
            sage: L = U + A
            sage: j = U.Emb(L)(L.module_generators()[:2])
            sage: phi = j.orthogonal_splitting()
            sage: S = phi.domain()
            sage: assert phi.codomain() is L
            sage: assert S.biproduct_factors()[0] is U
            sage: i = S.injection(0)
            sage: assert all(phi(i(v)) == j(v) for v in U.module_generators())
            sage: assert all(phi(phi.inverse()(v)) == v for v in L.module_generators())

        A primitive integral image can have a nontrivial gluing quotient:

        .. MATH::

            L=\langle1,1\rangle,\quad j(1)=(1,1),\quad
            j(S)^\perp=\mathbb Z(1,-1).

        Their sum has index two, so it is not an integral splitting.
        The same two subspaces do split after base change to ``QQ``::

            sage: P = Lattices(ZZ)([[1, 0], [0, 1]])
            sage: T = Lattices(ZZ)([[2]])
            sage: v = sum(P.module_generators(), P.zero())
            sage: j = T.Emb(P)((v,))
            sage: K = j.orthogonal_complement()
            sage: D = T + K
            sage: a = D.from_coproduct_cocone((j, K.inclusion()), codomain=P)
            sage: assert a.is_surjective() is False
            sage: Q = Lattices(QQ)([[1, 0], [0, 1]])
            sage: S = Lattices(QQ)([[2]])
            sage: jQ = S.Emb(Q)((sum(Q.module_generators(), Q.zero()),))
            sage: psi = jQ.orthogonal_splitting()
            sage: assert all(psi(psi.inverse()(v)) == v for v in Q.module_generators())

        The zero source gives the decomposition ``0 orthogonal_sum L``::

            sage: Z = Lattices(ZZ)(0)
            sage: phi = Z.Emb(U)(()).orthogonal_splitting()
            sage: assert phi.domain().biproduct_factors()[0] is Z
            sage: assert phi.codomain() is U
        """
        complement = self.orthogonal_complement()
        return (
            self.codomain()
            .orthogonal_decomposition((self, complement.inclusion()))
            .inverse()
        )

    def discriminant_inclusion(self):
        r"""Return ``A_S -> A_L`` for an orthogonal direct-summand embedding.

        For ``i:S -> L`` the extension-by-zero map on duals is the intrinsic
        contraction

        ``S^vee --g_S^vee--> S --i--> L --g_L--> L^vee``.

        It descends to an injective map of discriminant forms exactly when the
        displayed rational covectors are integral on ``L``; for an isometric
        embedding this is precisely the represented orthogonal direct-summand
        situation.  No matrix transpose convention enters the construction.

        If ``L`` is even the map preserves the quadratic discriminant forms.
        If ``L`` is odd, only the bilinear discriminant forms are functorial,
        so an even source has its quadratic refinement forgotten first.
        """
        source = self.domain()
        target = self.codomain()
        assert (
            _engine_ring(source.base_ring()) is SageZZ
            and _engine_ring(target.base_ring()) is SageZZ
        ), (
            f"the discriminant inclusion of {self} is computed only for ZZ-lattices, but {source} is over {source.base_ring()} and {target} is over {target.base_ring()}"
        )
        if not (
            source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
            and target.is_nondegenerate()
        ):
            raise ValueError(
                f"{self} has no discriminant inclusion: {source} and {target} must both be nondegenerate lattices of finite rank"
            )

        target_discriminant = target.discriminant_module()
        target_dual = target_discriminant.projection().domain()
        target_dual_labels = tuple(target_dual.module_generating_set())

        if target.is_even():
            source_form = source.discriminant_quadratic_form()
            target_form = target.discriminant_quadratic_form()
        else:
            source_form = source.discriminant_bilinear_form()
            target_form = target.discriminant_bilinear_form()

        source_rank = int(source.module_rank())
        rationals = source.base_ring().fraction_field()
        source_dual_form = source.gram_tensor().change_ring(rationals).dual_tensor()
        inclusion_tensor = _tensor_view(self).change_ring(rationals)
        target_form_tensor = target.gram_tensor().change_ring(rationals)
        target_ring = target.base_ring()

        images = {}
        for source_position, label in enumerate(source_form.module_generating_set()):
            basis_covector = tensor(
                rationals,
                (),
                (source_rank,),
                [
                    rationals.one() if index == source_position else rationals.zero()
                    for index in range(source_rank)
                ],
            )
            source_vector = source_dual_form * basis_covector
            target_vector = inclusion_tensor * source_vector
            extended_covector = target_form_tensor * target_vector
            if any(coefficient not in target_ring for coefficient in extended_covector):
                raise ValueError(
                    f"{self} has no discriminant inclusion: {source} is not an orthogonal "
                    f"direct summand of {target}, since extending by zero the dual vector "
                    f"of {source} at discriminant generator {label} gives a covector with coefficients "
                    f"outside {target_ring}"
                )
            integral_coefficients = tuple(
                target_ring(coefficient) for coefficient in extended_covector
            )
            dual_element = target_dual.linear_combination(
                {
                    target_label: coefficient
                    for target_label, coefficient in zip(
                        target_dual_labels,
                        integral_coefficients,
                        strict=True,
                    )
                    if coefficient
                }
            )
            images[label] = target_discriminant.projection()(dual_element)

        return source_form.Mono(target_form)(images, quadratic=target.is_even())

    def _assert_finite_index_overlattice(self) -> None:
        r"""State the hypotheses ``M <= L <= M^#`` under which glue is a subgroup of ``A_M``.

        For ``j: M -> L`` of finite index between nondegenerate lattices of
        finite rank over ``ZZ`` with ``L`` integral, ``L <= L^# <= M^#``.
        """
        source = self.domain()
        target = self.codomain()
        assert (
            source.base_ring() is _owned_integers()
            and target.base_ring() is _owned_integers()
        ), (
            f"the glue of {self} is a subgroup of the discriminant group A_M, defined here for lattices "
            f"over ZZ, but {source} is over {source.base_ring()} and {target} over {target.base_ring()}"
        )
        assert (
            source.module_rank().is_finite()
            and source.module_rank() == target.module_rank()
        ), (
            f"{self} is not of finite index: {source} has rank {source.module_rank()} and {target} "
            f"has rank {target.module_rank()}"
        )
        assert source.is_nondegenerate() is True, (
            f"the glue of {self} lies in A_M = M^#/M, which is finite only for nondegenerate M, "
            f"and {source} is not known to be nondegenerate"
        )

    @cached_method
    def gluing_subgroup(self):
        r"""Return ``L/M`` as the subgroup of ``A_M = M^#/M`` it defines.

        For a finite-index embedding ``j: M -> L`` of nondegenerate lattices
        over ``ZZ`` with ``L`` integral, ``M <= L <= L^# <= M^#``, so ``L/M``
        is a subgroup of ``A_M``.  The class of ``x`` in ``L`` is the element
        of ``M^#`` with dual-basis coordinates ``b(j e_k, x)``, the pairing
        ``M x L -> ZZ`` obtained by pulling ``b_L`` back along ``(j, 1_L)``.
        """
        self._assert_finite_index_overlattice()
        source = self.domain()
        lattice = self.codomain()
        ring = lattice.base_ring()
        discriminant = source.discriminant_group()
        identity = lattice.module_category().Mor(lattice, lattice).identity()
        pairing = lattice.gram_tensor().pullback(self, identity)
        discriminant_labels = tuple(discriminant.module_generating_set())
        classes = tuple(
            discriminant.linear_combination(
                {
                    label: ring(pairing[row, column])
                    for row, label in enumerate(discriminant_labels)
                    if pairing[row, column]
                }
            )
            for column, _generator in enumerate(lattice.module_generating_set())
        )
        return discriminant.subobject_generated_by(classes)

    @cached_method
    def gluing_anti_isometry(self, left_summand):
        r"""Return the anti-isometry ``A_S ⊇ H_S -> A_T(-1)`` this glue induces.

        For the finite-index embedding ``j: M -> L`` with ``M = S ⊥ T``, the
        glue ``L/M`` is the graph of an anti-isometry ``gamma: A_S -> A_T``
        (Nikulin, *Integral symmetric bilinear forms and some of their
        applications*, Prop. 1.5.1): ``L`` is integral, so its values satisfy
        ``q_S(s) + q_T(t) = 0`` on the graph, respectively ``b_S(s_1, s_2) +
        b_T(t_1, t_2) = 0`` when ``L`` is odd.  The codomain is therefore
        ``A_T`` carrying the negated form, and the returned witness is an
        ordinary isometry onto it.

        ``left_summand`` is the subobject ``S``, either of ``M`` or already of
        ``L``: ``T`` is its orthogonal complement in whichever of the two it
        lies in, computed here.  The construction is
        :meth:`Lattices.ParentMethods.glue_map` on the two summands' images in
        ``L``: that owner already builds the graph from ``L``'s own generators
        and states both parities, so this method states the embedding-level
        identity and checks the scope, and duplicates no arithmetic.

        What is checked here rather than assumed is that the two summands are
        the whole of ``M``, which is what makes this glue *this* embedding's:
        ``[L : M]`` must equal the order of the glue the summands induce, and
        it must also be the order of :meth:`gluing_subgroup`.  If ``S`` and
        ``T`` spanned a proper sublattice of ``M``, the summands' glue would be
        strictly larger than ``L/M`` and the first equality would fail.
        """
        self._assert_finite_index_overlattice()
        source = self.domain()
        lattice = self.codomain()
        ring = source.base_ring()
        from sage_extensions.categories.modules.pure.modules import ModuleSubobjects

        left = left_summand
        if left not in ModuleSubobjects(ring):
            raise ValueError(
                f"cannot form the gluing anti-isometry of {self} along {left}: the left summand "
                f"must be a sublattice of {source} or of {lattice}"
            )
        ambient = left.inclusion().codomain()
        match ambient is lattice, ambient is source:
            case True, _:
                left_image = left
                right_image = lattice.orthogonal_complement(left)
            case False, True:

                def image_in_codomain(summand):
                    inclusion = summand.inclusion()
                    return lattice.subobject_on(
                        tuple(
                            self(inclusion(summand.module_generator(label)))
                            for label in summand.module_generating_set()
                        )
                    )

                right = source.orthogonal_complement(left)
                right_image = image_in_codomain(right)
                left_image = image_in_codomain(left)
            case _:
                raise ValueError(
                    f"cannot form the gluing anti-isometry of {self} along {left}: the summand is a "
                    f"sublattice of {ambient}, which is neither {source} nor {lattice}"
                )
        ranks = (
            int(left_image.module_rank()),
            int(right_image.module_rank()),
            int(source.module_rank()),
        )
        assert ranks[0] + ranks[1] == ranks[2], (
            f"cannot read {source} as the orthogonal sum of {left} and its complement: their ranks "
            f"are {ranks[0]} and {ranks[1]}, and {source} has rank {ranks[2]}; the glue of {self} is "
            f"the graph of an anti-isometry only for a primitive extension"
        )
        witness = lattice.glue_map(left_image, right_image)

        index = self.index()
        graph_order = witness.domain().cardinality()
        assert index == graph_order, (
            f"the summands of {self} do not present its own glue: [{lattice} : {source}] is "
            f"{index}, but {left} and its complement induce a glue of order {graph_order}; the "
            f"summands span a proper sublattice of {source}, so their anti-isometry is not the "
            f"graph of {self}'s glue"
        )
        return witness

    def discriminant_isometry_extension(self, automorphism):
        r"""Descend a glue-preserving isometry of ``A_M`` to ``A_L``.

        For this finite-index embedding ``j: M -> L``, put ``H = L/M``
        inside ``A_M``.  An isometry preserving ``H`` induces an isometry
        of ``H^perp/H = A_L``.  The canonical identification is retained
        through the dual inclusion ``j^*: L^# -> M^#``: lift a class of
        ``A_L`` to ``L^#``, apply the finite isometry to its class in
        ``A_M``, and lift the result back through ``j^*``.  Preservation
        of ``H^perp`` makes that last lift integral, and changing its
        representative by ``M`` changes its image by an element of ``L``.

        This uses only the finite discriminant isometry.  A lift to an
        arithmetic isometry of ``M`` is not required.
        """
        self._assert_finite_index_overlattice()
        source = self.domain()
        lattice = self.codomain()
        source_form = source.discriminant_group()
        target_form = lattice.discriminant_group()
        if automorphism not in source_form.orthogonal_group():
            raise ValueError(
                f"{automorphism} cannot descend along {self}: it must be an "
                f"isometry of the discriminant form {source_form}"
            )
        glue = self.gluing_subgroup().inclusion()
        if any(
            not glue.is_in_image(automorphism(glue(generator)))
            for generator in glue.domain().module_generators()
        ):
            raise ValueError(
                f"{automorphism} cannot descend along {self}: it does not "
                f"preserve the glue subgroup {glue.domain()} of {source_form}"
            )

        dualization = Modules(lattice.base_ring()).dualization()
        opposite = dualization.domain()
        opposite_inclusion = opposite.Mor(
            opposite.object(lattice), opposite.object(source)
        )(self)
        dual_inclusion = (
            source.dual_lattice_to_linear_dual().inverse()
            * dualization(opposite_inclusion)
            * lattice.dual_lattice_to_linear_dual()
        )

        def descended_images(action):
            images = {}
            for label in target_form.module_generating_set():
                lifted = target_form.dual_lattice_lift(
                    target_form.module_generator(label)
                )
                source_class = source_form.projection()(dual_inclusion(lifted))
                moved_lift = source_form.dual_lattice_lift(action(source_class))
                target_lift = dual_inclusion.lift(moved_lift)
                images[label] = target_form.projection()(target_lift)
            return images

        morphisms = target_form.module_category().Mor(target_form, target_form)
        induced = _torsion_form_isometry(
            morphisms(descended_images(automorphism)),
            morphisms(descended_images(~automorphism)),
            quadratic=lattice.is_even(),
        )
        return target_form.orthogonal_group().from_morphism(induced)

    @cached_method
    def _scaled_lattice_generator_lifts(self):
        r"""The index and the fixed lifts ``j^-1(m e_i)`` used by every extension test."""
        lattice = self.codomain()
        scalar = lattice.base_ring()(int(self.index().finite_value()))
        return scalar, {
            label: self.lift(
                lattice.scalar_multiple(scalar, lattice.module_generator(label))
            )
            for label in lattice.module_generating_set()
        }

    def _scaled_isometry_images(self, isometry):
        r"""Return ``m`` and the images ``j h j^{-1}(m e_i)``.

        ``m L`` lies in ``j(M)`` because ``m`` annihilates ``L/M``.
        """
        self._assert_finite_index_overlattice()
        source = self.domain()
        lattice = self.codomain()
        assert isometry in source.O(), (
            f"{isometry} cannot be extended along {self}: it is not an isometry of {source}"
        )
        scalar, lifted = self._scaled_lattice_generator_lifts()
        images = {
            label: self(isometry(lifted[label]))
            for label in lattice.module_generating_set()
        }
        return scalar, images

    def _divide_lattice_element(self, element, scalar):
        r"""Return ``element/scalar`` in the codomain lattice, or ``None`` when it is not integral."""
        lattice = self.codomain()
        coordinates = element.to_vector()
        divided = {}
        for label in lattice.module_generating_set():
            coefficient = coordinates(label)
            quotient = coefficient // scalar
            if scalar * quotient != coefficient:
                return None
            if quotient:
                divided[label] = quotient
        return lattice.linear_combination(divided)

    def isometry_extends(self, isometry) -> bool:
        r"""Whether ``h`` in ``O(M)`` satisfies ``h_Q(L) = L`` for this finite-index ``j: M -> L``.

        ``h_Q`` maps ``x`` to ``(1/m) j h j^{-1}(m x)``; it preserves ``L``
        exactly when every ``j h j^{-1}(m x)``, ``x`` a generator, lies in
        ``m L``, since ``h_Q`` is an isometry of ``L tensor QQ`` and ``L``
        has the rank of ``M``.
        """
        scalar, images = self._scaled_isometry_images(isometry)
        return all(
            self._divide_lattice_element(image, scalar) is not None
            for image in images.values()
        )

    def isometry_extension(self, isometry):
        r"""Return ``h_Q`` restricted to ``L``, for ``h`` in ``O(M)`` with ``h_Q(L) = L``.

        This is the restriction ``O(M_Q)_L -> O(L)`` applied to the base
        change of ``h``; it is computed as ``x -> (1/m) j h j^{-1}(m x)``.
        """
        scalar, images = self._scaled_isometry_images(isometry)
        divided = {
            label: self._divide_lattice_element(image, scalar)
            for label, image in images.items()
        }
        assert all(image is not None for image in divided.values()), (
            f"{isometry} does not extend to an isometry of {self.codomain()}: its rational extension "
            f"along {self} does not map {self.codomain()} into itself"
        )
        return self.codomain().O()(lambda label: divided[label])

    def extended_subgroup(self, subgroup):
        r"""Return ``{h in H : h_Q(L) = L}`` restricted to ``O(L)``, for ``H <= O(M)``.

        Because ``M <= L <= M^#``, ``h`` in ``O(M)`` preserves ``L`` exactly
        when its image under ``rho_M: O(M) -> O(A_M)`` stabilizes ``L/M``
        (:meth:`gluing_subgroup`).  So the subgroup is the stabilizer of the
        point ``L/M`` in the finite ``H``-set of submodules of ``A_M``, ``H``
        acting through ``rho_M``; it has index at most the number of
        submodules of ``A_M`` in ``H``, its Schreier generators come from the
        finite action, and each is carried to ``O(L)`` by
        :meth:`isometry_extension`.  ``H`` must supply group generators.
        The result is the subgroup of ``O(L)`` those extensions generate.
        """
        from sage_extensions.categories.group.g_sets import FiniteGSets

        self._assert_finite_index_overlattice()
        source = self.domain()
        inclusion = _subgroup_inclusion_into(subgroup, source.O())
        points = source.discriminant_group().elements()
        restricted = FiniteGSets(subgroup)(
            points,
            lambda element, point: inclusion(element).discriminant_isometry()(point),
        )
        glue = self.gluing_subgroup().inclusion()
        subset = points.power_set()(
            tuple(glue(point) for point in glue.domain().elements())
        )
        extending = restricted.setwise_stabilizer(subset)
        into_source = inclusion * extending.inclusion()
        return (
            self.codomain()
            .O()
            .subgroup(
                finite_ordered_set(
                    tuple(
                        self.isometry_extension(into_source(generator))
                        for generator in extending.group_generators()
                    )
                )
            )
        )


def _subgroup_inclusion_into(subgroup, group):
    r"""Return the composite of subgroup inclusions ``H -> ... -> G``, the identity when ``H`` is ``G``."""
    inclusion = (
        group.Mor(group).identity() if subgroup is group else subgroup.inclusion()
    )
    current = subgroup if subgroup is group else subgroup.supergroup()
    while current is not group:
        assert current.supergroup() is not current, (
            f"{subgroup} is not a subgroup of {group}: its chain of supergroups ends at {current}"
        )
        inclusion = current.inclusion() * inclusion
        current = current.supergroup()
    return inclusion


LatticeEmbedding = LatticeEmbeddingMethods


class LatticeIsometryMethods:
    r"""An invertible lattice morphism."""

    def __init__(self, parent, images, *, inverse_computation=None) -> None:
        self._isometry_inverse_computation = inverse_computation
        domain = parent.domain()
        codomain = parent.codomain()
        if images in domain.module_category().Core().Mor(domain, codomain):
            forward = domain.module_category().Mor(domain, codomain)(images.forward())
            self._underlying_module_isomorphism = images
            inverse_computation = inverse_computation or (
                lambda: codomain.Mor(domain)(
                    lambda label: images.inverse()(codomain.module_generator(label))
                )
            )
            self._initialize_formed_module_arrow(parent, forward)
            super().__init__(parent, forward, inverse_computation)
            return
        self._underlying_module_isomorphism = None
        if isinstance(images, LatticeMorphismMethods):
            images = images.module_morphism()
        forward = domain.module_category().Mor(domain, codomain)(images)
        if inverse_computation is None:
            if domain.module_rank().is_finite() and codomain.module_rank().is_finite():

                def inverse_computation():
                    inverse_matrix = _engine_matrix(_module_matrix(forward)).inverse()
                    linear = _morphism_from_engine_matrix(
                        codomain.module_category().Mor(codomain, domain),
                        inverse_matrix,
                    )
                    parent = codomain.Mor(domain)
                    return parent.element_class(parent, linear)
            else:
                inverse_computation = lambda: codomain.Mor(domain)(
                    lambda label: forward.lift(codomain.module_generator(label))
                )
        self._isometry_inverse_computation = inverse_computation
        self._initialize_formed_module_arrow(parent, forward)
        super().__init__(parent, forward, inverse_computation)

    def _initialize_formed_module_arrow(self, parent, forward) -> None:
        r"""Initialize this isometry as the formed-module arrow it is.

        An isometry of lattices is a lattice morphism, so it carries the datum
        :class:`FormedModuleMorphism` defines: the retained module component,
        the value-object component and the element evaluation.  This class
        enters through the isomorphism contract, whose own initializer stores
        only the forward/inverse pair, so that half would otherwise be left
        unset while the class is placed in ``ModuleMorphismMethods`` by
        inheritance (``OWN-22``).

        The module component is the one already retained by the caller: the
        module Mor constructor returns an arrow of its own parent unchanged,
        so nothing is rebuilt and no defining data is re-checked here.
        """
        LatticeMorphismMethods.__init__(self, parent, forward)

    def is_surjective(self) -> bool:
        r"""True: membership in the isometry Mor states it (``OWN-22``)."""
        return True

    @validator
    def validate_surjectivity(self) -> None:
        r"""Raise ``ValueError`` unless ``coker(f) = 0`` is established for the underlying linear map."""
        domain = self.domain()
        decision = self.module_morphism().is_surjective()
        if decision is False:
            raise ValueError(
                f"{domain} -> {self.codomain()} is not an isometry: it is not surjective"
            )
        if decision is not True:
            raise ValueError(
                f"cannot accept {domain} -> {self.codomain()} as an isometry: its surjectivity cannot be decided"
            )

    @cached_method
    def _coordinate_tensor(self):
        r"""The type-``(1,1)`` tensor of this isometry in the chosen framings, computed once."""
        return _tensor_view(self)

    def base_change(self, ring_map):
        r"""Extend this isometry along the selected ring map as an isometry.

        Scalar extension preserves inverse pairs and the defining form
        equation. Retain those facts explicitly instead of forgetting to a
        bare module morphism and re-proving surjectivity and form preservation
        in the target lattice hom-set.
        """
        ring = self.domain().base_ring()
        if self.codomain().base_ring() is not ring or ring_map.domain() is not ring:
            raise ValueError(
                "a lattice isometry can only be base changed along a map out "
                "of the common base ring of its endpoints"
            )
        scalar_extension = Modules(ring).scalar_extension(ring_map)
        source = scalar_extension(self.domain())
        target = scalar_extension(self.codomain())
        forward = scalar_extension(self)
        inverse = scalar_extension(self.inverse())
        module_isomorphism = (
            source.module_category()
            .Core()
            .Mor(
                source,
                target,
            )
            ._from_known_inverse_pair(
                forward,
                inverse,
            )
        )
        homset = source.Isom(target)
        return homset.element_class(homset, module_isomorphism)

    def extension_across(
        self,
        source_vector,
        target_vector,
        *,
        source_inclusion=None,
        target_inclusion=None,
    ):
        r"""Extend this perpendicular isometry over the common fraction field.

        The endpoints must admit specified codimension-one embeddings into
        the vectors' ambient lattices. The vectors must have the same nonzero
        square. Their lines and perpendicular spaces then give orthogonal
        direct sums, so the extension is unique. No signature hypothesis is
        needed. The result retains the scalar-extended ambient endpoints.

        The defining splitting is
        ``LeanCategories.Lattices.Valued.isCompl_span_anisotropicComplement``
        in ``Lattices/Valued/OrthogonalSplitting.lean``.

        EXAMPLES::

            sage: L = Lattices(ZZ)([[2, 0, 0], [0, 2, 0], [0, 0, -2]])
            sage: v = L.basis_vector(0)
            sage: P = L.subobject_on((v,)).orthogonal_complement()
            sage: a = P.Isom(P)(lambda s: -P.module_generator(s))
            sage: g = a.extension_across(v, v)
            sage: g.is_integral_on(L) and L.integral_isometry(g)(v) == v
            True
            sage: L.integral_isometry(g)(L.basis_vector(1)) == -L.basis_vector(1)
            True
            sage: a.extension_across(v, v, source_inclusion=P.inclusion(), target_inclusion=P.inclusion()).is_integral_on(L)
            True
            sage: w = L.basis_vector(1)
            sage: Q = L.subobject_on((w,)).orthogonal_complement()
            sage: P is not Q
            True
            sage: between = P.Isom(Q)(lambda s: Q.module_generator(s))
            sage: between.extension_across(v, w, source_inclusion=P.inclusion(), target_inclusion=Q.inclusion()).is_integral_on(L)
            True
            sage: between.extension_across(v, w, source_inclusion=Q.inclusion(), target_inclusion=P.inclusion())
            Traceback (most recent call last):
            ...
            ValueError: the perpendicular embedding must start at the corresponding isometry endpoint
            sage: neg = P.Isom(P)(lambda s: -P.module_generator(s))
            sage: j = P.inclusion()
            sage: twisted = j * neg
            sage: twisted != j
            True
            sage: g = P.Isom(P).identity().extension_across(v, v, source_inclusion=twisted, target_inclusion=j)
            sage: h = L.integral_isometry(g)
            sage: all(h(twisted(x)) == j(x) for x in P.module_generators())
            True
            sage: a.extension_across(L.zero(), L.zero())
            Traceback (most recent call last):
            ...
            ValueError: orthogonal extension requires equal nonzero vector squares
        """
        source = source_vector.parent()
        target = target_vector.parent()
        ring = source.base_ring()
        if target.base_ring() is not ring:
            raise ValueError("orthogonal extension requires a common base ring")
        if not source_vector.q() or source_vector.q() != target_vector.q():
            raise ValueError(
                "orthogonal extension requires equal nonzero vector squares"
            )
        if source_inclusion is None:
            source_inclusion = self.domain().inclusion()
        if target_inclusion is None:
            target_inclusion = self.codomain().inclusion()
        for inclusion, endpoint, ambient, vector in (
            (source_inclusion, self.domain(), source, source_vector),
            (target_inclusion, self.codomain(), target, target_vector),
        ):
            if inclusion.codomain() is not ambient:
                raise ValueError(
                    "the perpendicular inclusion has the wrong ambient lattice"
                )
            if inclusion.domain() is not endpoint:
                raise ValueError(
                    "the perpendicular embedding must start at the corresponding isometry endpoint"
                )
            if inclusion.domain().module_rank() + 1 != ambient.module_rank():
                raise ValueError(
                    "the perpendicular subobject must have codimension one"
                )
            if any(
                ambient.b(vector, inclusion(x))
                for x in inclusion.domain().module_generators()
            ):
                raise ValueError(
                    "the subobject is not perpendicular to the selected vector"
                )
        fraction_map = ring.fraction_field_map()
        rational_source = source.base_change(fraction_map)
        rational_target = target.base_change(fraction_map)
        source_embedding = source_inclusion.base_change(fraction_map)
        target_embedding = target_inclusion.base_change(fraction_map)
        restriction = self.base_change(fraction_map)
        source_coordinates = source_vector.to_vector()
        target_coordinates = target_vector.to_vector()
        v = rational_source.linear_combination(
            {
                label: fraction_map(source_coordinates(label))
                for label in source_coordinates.support().domain()
            }
        )
        w = rational_target.linear_combination(
            {
                label: fraction_map(target_coordinates(label))
                for label in target_coordinates.support().domain()
            }
        )
        source_line = rational_source.subobject_on((v,))
        target_line = rational_target.subobject_on((w,))
        source_splitting = rational_source.orthogonal_decomposition(
            (source_line.inclusion(), source_embedding)
        )
        target_splitting = rational_target.orthogonal_decomposition(
            (target_line.inclusion(), target_embedding)
        )

        def line_image(label):
            x = source_line.inclusion()(source_line.module_generator(label))
            coefficient = rational_source.b(x, v) / v.q()
            return target_line.inclusion().lift(
                rational_target.scalar_multiple(coefficient, w)
            )

        line_isometry = source_line.Isom(target_line)(line_image)
        source_sum = source_splitting.codomain()
        target_sum = target_splitting.codomain()
        assembled = source_sum.from_coproduct_cocone(
            (
                target_sum.injection(0) * line_isometry,
                target_sum.injection(1) * restriction,
            )
        )
        sum_isometry = source_sum.Isom(target_sum)(
            lambda label: assembled(source_sum.module_generator(label))
        )
        return target_splitting.inverse() * sum_isometry * source_splitting

    def is_integral_on(self, source, target=None):
        r"""Decide whether this rational map sends ``source`` into ``target``.

        For an endomorphism, ``target`` defaults to ``source``. Otherwise
        the target integral structure must be supplied: a rational vector
        space alone does not specify an integral lattice.

        EXAMPLES::

            sage: L = Lattices(ZZ)("U")
            sage: V = L.vector_space()
            sage: labels = tuple(V.module_generating_set())
            sage: e, f = V.module_generator(labels[0]), V.module_generator(labels[1])
            sage: phi = V.Isom(V)(lambda j: V.scalar_multiple(QQ(2), e) if j == labels[0] else V.scalar_multiple(QQ(1)/QQ(2), f))
            sage: phi.is_integral_on(L)
            False
            sage: phi.integral_restriction(L, L) is None
            True
        """
        if target is None:
            target = source
        ring = source.base_ring()
        fraction_map = ring.fraction_field_map()
        if target.base_ring() is not ring:
            raise ValueError("integrality requires a common integral scalar ring")
        if self.domain() is not source.base_change(
            fraction_map
        ) or self.codomain() is not target.base_change(fraction_map):
            raise ValueError(
                "integrality requires the source and target integral structures of this rational map"
            )
        restrict = Modules(fraction_map.codomain()).restriction_of_scalars(fraction_map)
        return (
            restrict(self)
            * ModulesOverIntegralDomains(ring)(source).generic_fibre_map()
        ).factor_through_or_none(
            ModulesOverIntegralDomains(ring)(target).generic_fibre_map()
        ) is not None

    def witt_extension_locus(self, source_inclusion, target_inclusion):
        r"""The full locus of ambient isometries extending this partial isometry."""
        from sage_extensions.categories.sets.set_categories import Sets

        if (
            source_inclusion.domain() is not self.domain()
            or target_inclusion.domain() is not self.codomain()
        ):
            raise ValueError(
                "the inclusions must start at the endpoints of the partial isometry"
            )
        source, target = source_inclusion.codomain(), target_inclusion.codomain()
        maps = Modules(source.base_ring()).Mor(self.domain(), target)
        isometries = source.Isom(target)
        restriction = Sets().Mor(isometries, maps)(
            lambda extension: (
                Modules(source.base_ring()).Mor(source, target)(extension)
                * source_inclusion
            )
        )
        prescribed = (
            Modules(source.base_ring()).Mor(self.codomain(), target)(target_inclusion)
            * self
        )
        constant = Sets().Mor(isometries, maps)(lambda extension: prescribed)
        return Sets().equalizer_construction(restriction, constant)

    def witt_extension(self, source_inclusion, target_inclusion):
        r"""Extend a coisotropic partial rational isometry, or a radical-compatible hyperplane isometry.

        For nondegenerate ambient spaces and coisotropic specified spaces,
        the affine pairing equations and the symmetric linear norm correction
        give an extension in every codimension.  A saturated homogeneous
        correction removes avoidable denominators.  The complementary frame
        is the Euclidean nullspace in the chosen framing; all form equations
        use the actual quadratic forms.

        For the remaining codimension-one cases, the affine pairing fibre supplies the image of a complementary vector.
        Its norm equation is linear for an isotropic normal, and quadratic
        otherwise. A complementary ambient radical vector is handled as a
        radical vector. This is the codimension-one Witt construction; the
        isotropic norm correction is the one in sage-indefinite-port at
        709f81a, ``CodimensionOneIsotropicExtension.rational_extension``.
        The extension locus retains the square with the two given inclusions.

        EXAMPLES::

            sage: L = Lattices(ZZ)("U") + Lattices(ZZ)([[2]])
            sage: V = L.base_change(ZZ.fraction_field_map())
            sage: e, f, a = tuple(V.module_generators())
            sage: H = V.subobject_on((e, a))
            sage: i = H.inclusion()
            sage: u, v = tuple(H.module_generators())
            sage: partial = H.Isom(H)((u, -v))
            sage: extension = partial.witt_extension(i, i)
            sage: all(extension(i(x)) == i(partial(x)) for x in H.module_generators())
            True
            sage: extension.inverse() * extension == V.Isom(V).identity()
            True

        A maximal isotropic plane has codimension two.  Its full linear
        group extends, including a swap and a transvection::

            sage: V = (Lattices(ZZ)("U") + Lattices(ZZ)("U")).vector_space()
            sage: e, f, a, b = tuple(V.module_generators())
            sage: H = V.subobject_on((e, a))
            sage: u, v = tuple(H.module_generators())
            sage: i = H.inclusion()
            sage: partials = (H.Isom(H)((v, u)), H.Isom(H)((u + v, v)))
            sage: extensions = tuple(p.witt_extension(i, i) for p in partials)
            sage: all(g(i(x)) == i(p(x)) for p, g in zip(partials, extensions) for x in H.module_generators())
            True
            sage: all(g.inverse() * g == V.Isom(V).identity() for g in extensions)
            True

            sage: W = Lattices(QQ)([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
            sage: e, f, r = tuple(W.module_generators())
            sage: H = W.subobject_on((e + f, r))
            sage: u, v = tuple(H.module_generators())
            sage: swap = H.Isom(H)((v, u))
            sage: swap.witt_extension(H.inclusion(), H.inclusion())
            Traceback (most recent call last):
            ...
            ValueError: the partial isometry does not identify the ambient radical intersections
        """
        locus = self.witt_extension_locus(source_inclusion, target_inclusion)
        source, target = source_inclusion.codomain(), target_inclusion.codomain()
        field = source.base_ring()
        if field is not _owned_rationals() or target.base_ring() is not field:
            raise TypeError(
                "this extension computation requires rational quadratic spaces"
            )
        coisotropic = _engine_coisotropic_witt_extension(
            self, source_inclusion, target_inclusion
        )
        if coisotropic is not None:
            extension = source.Isom(target)._isometry_from_column_matrix(
                _engine_column_matrix_from_row_action(coisotropic)
            )
            points = locus.object()
            return points.inclusion()(points._retain_admitted_member(extension))
        for inclusion in (source_inclusion, target_inclusion):
            if (
                inclusion.domain().module_rank() + 1
                != inclusion.codomain().module_rank()
            ):
                raise ValueError(
                    "the specified subspaces must be coisotropic in nondegenerate spaces or have codimension one"
                )
        source_radical = source.metric_map().kernel()
        target_radical = target.metric_map().kernel()
        if source_radical.module_rank() != target_radical.module_rank():
            raise ValueError(
                "isometric ambient spaces must have radicals of equal dimension"
            )
        for partial, first, second, ambient in (
            (self, source_inclusion, target_inclusion, target),
            (self.inverse(), target_inclusion, source_inclusion, source),
        ):
            intersection = (first.codomain().metric_map() * first).kernel()
            for vector in intersection.module_generators():
                image = second(partial(intersection.inclusion()(vector)))
                if (
                    ambient.metric_map()(image)
                    != ambient.metric_map().codomain().zero()
                ):
                    raise ValueError(
                        "the partial isometry does not identify the ambient radical intersections"
                    )

        radical_complements = tuple(
            source_radical.inclusion()(vector)
            for vector in source_radical.module_generators()
            if not source_inclusion.is_in_image(source_radical.inclusion()(vector))
        )
        target_radical_complements = tuple(
            target_radical.inclusion()(vector)
            for vector in target_radical.module_generators()
            if not target_inclusion.is_in_image(target_radical.inclusion()(vector))
        )
        if bool(radical_complements) != bool(target_radical_complements):
            raise ValueError(
                "the specified hyperplanes have incompatible ambient-radical intersections"
            )
        if radical_complements:
            source_vector = radical_complements[0]
            target_vector = target_radical_complements[0]
        else:
            source_vector = next(
                vector
                for vector in source.module_generators()
                if not source_inclusion.is_in_image(vector)
            )
            scalars = field.regular_module()
            functionals = Modules(field).Mor(self.domain(), scalars)
            pairing = Modules(field).Mor(target, functionals)(
                lambda label: functionals(
                    lambda index: scalars(
                        target.b(
                            target.module_generator(label),
                            target_inclusion(
                                self(self.domain().module_generator(index))
                            ),
                        )
                    )
                )
            )
            prescribed = functionals(
                lambda label: scalars(
                    source.b(
                        source_vector,
                        source_inclusion(self.domain().module_generator(label)),
                    )
                )
            )
            target_vector = pairing.solution_fibre(prescribed).base_point()
            perpendicular = pairing.kernel()
            normal = next(
                perpendicular.inclusion()(vector)
                for vector in perpendicular.module_generators()
                if not target_radical.inclusion().is_in_image(
                    perpendicular.inclusion()(vector)
                )
            )
            a = target.q(normal)
            b = field(2) * target.b(target_vector, normal)
            c = target.q(target_vector) - source.q(source_vector)
            if a == field.zero():
                if b == field.zero():
                    if c != field.zero():
                        raise ValueError(
                            "the complementary norm equation has no solution"
                        )
                    parameters = (field.zero(), field.one())
                else:
                    parameters = (-c / b,)
            else:
                discriminant = b * b - field(4) * a * c
                if not discriminant.is_square():
                    raise ValueError(
                        "the complementary norm equation has no rational solution"
                    )
                root = discriminant.sqrt()
                parameters = (
                    (-b + root) / (field(2) * a),
                    (-b - root) / (field(2) * a),
                )
            candidates = tuple(
                target_vector + target.scalar_multiple(t, normal) for t in parameters
            )
            target_vector = next(
                (
                    vector
                    for vector in candidates
                    if not target_inclusion.is_in_image(vector)
                ),
                None,
            )
            if target_vector is None:
                raise ValueError(
                    "no norm-compatible complementary vector extends the partial isometry"
                )

        scalars = field.regular_module()
        frame = Modules(field).biproduct((self.domain(), scalars))
        source_map = frame.from_summands(
            source_inclusion,
            Modules(field).Mor(scalars, source)(lambda label: source_vector),
        )
        target_map = frame.from_summands(
            target_inclusion * self,
            Modules(field).Mor(scalars, target)(lambda label: target_vector),
        )
        extended_map = target_map * source_map.section()
        extension = source.Isom(target)(
            lambda label: extended_map(source.module_generator(label))
        )
        points = locus.object()
        return points.inclusion()(points(extension))

    def integral_restriction(self, source, target):
        r"""Return the induced lattice isometry, or ``None`` if it is not integral.

        ``self`` must have the fraction-field extensions of ``source`` and
        ``target`` as endpoints. Both the map and its inverse must preserve
        the respective lattices; an integral embedding alone is insufficient.

        On finite equal ranks over the owned integers the forward factor
        answers alone, by the exact unimodular reading: a square integral
        matrix has an integral two-sided inverse exactly when its
        determinant is ``+-1``, and that inverse is the coordinate matrix of
        what the general route below computes as the rational preimage of
        the lattice map's inverse.  A non-unit determinant is therefore
        ``None`` without the second preimage computation or the engine
        inverse of the lattice map, and a unit determinant gives the
        backward factor by integer matrix inversion.  The reading is gated
        to the owned integers: over a general common base ring its units
        are not ``+-1`` and a plain integer cast can refuse or truncate a
        valid scalar, so outside the owned integers the maintained
        inverse-then-preimage route answers, and
        unequal or non-finite ranks keep it too.
        """
        ring = source.base_ring()
        if target.base_ring() is not ring:
            raise ValueError("integral restriction requires a common base ring")
        fraction_map = ring.fraction_field_map()
        if self.domain() is not source.base_change(
            fraction_map
        ) or self.codomain() is not target.base_change(fraction_map):
            raise ValueError(
                "the isometry must join the selected lattices' fraction-field extensions"
            )
        restrict = Modules(fraction_map.codomain()).restriction_of_scalars(fraction_map)
        source_inclusion = ModulesOverIntegralDomains(ring)(source).generic_fibre_map()
        target_inclusion = ModulesOverIntegralDomains(ring)(target).generic_fibre_map()
        rational_source = self.domain()
        rational_target = self.codomain()
        if (
            source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.module_rank() == target.module_rank()
            and ring is _owned_integers()
        ):
            rational_matrix = _engine_matrix(_module_matrix(self))
            if any(not entry.is_integer() for entry in rational_matrix.list()):
                return None
            coordinates = rational_matrix.change_ring(SageZZ)
            if int(coordinates.determinant()) not in (1, -1):
                return None
            forward = _morphism_from_engine_matrix(
                source.module_category().Mor(source, target), coordinates
            )
            backward = _morphism_from_engine_matrix(
                source.module_category().Mor(target, source),
                coordinates.inverse().change_ring(SageZZ),
            )
        else:
            linear = rational_source.module_category().Mor(
                rational_source, rational_target
            )(self)
            forward = (restrict(linear) * source_inclusion).factor_through_or_none(
                target_inclusion
            )
            if forward is None:
                return None
            inverse = self.inverse()
            inverse_linear = rational_target.module_category().Mor(
                rational_target, rational_source
            )(inverse)
            backward = (
                restrict(inverse_linear) * target_inclusion
            ).factor_through_or_none(source_inclusion)
            if backward is None:
                return None
        module_isomorphism = Modules(ring).Core().Mor(source, target)(forward, backward)
        homset = source.Isom(target)
        return homset.element_class(homset, module_isomorphism)

    def integral_similarity(self, source, target):
        r"""Clear the least integral denominator, retaining ``sigma=N*self``.

        The result is a formed module embedding from source to target with
        form multiplier ``N^2``. Its ``scale()`` is ``N`` and its image
        is the integral image submodule, which may have nontrivial index.
        For ``diag(2,1/2)`` on U, these are 2, 4, and index 4 respectively.
        """
        from sage_extensions.categories.modules.framed.formed.form_modules import (
            FormModules,
        )

        ideal = self.denominator_ideal(source, target)
        (scale,) = tuple(ideal.ideal_generators())
        ring = source.base_ring()
        field_map = ring.fraction_field_map()
        restrict = Modules(field_map.codomain()).restriction_of_scalars(field_map)
        rational = (
            restrict(self)
            * ModulesOverIntegralDomains(ring)(source).generic_fibre_map()
        )
        scaled = Modules(ring).Mor(source, rational.codomain())(
            lambda label: rational.codomain().scalar_multiple(
                scale, rational(source.module_generator(label))
            )
        )
        integral = scaled.factor_through_or_none(
            ModulesOverIntegralDomains(ring)(target).generic_fibre_map()
        )
        if integral is None:
            raise ArithmeticError(
                "the denominator ideal failed to clear the rational map"
            )
        values = ring.regular_module()
        value_map = Modules(ring).Mor(values, values)(
            lambda label: values.scalar_multiple(
                scale * scale, values.module_generator(label)
            )
        )
        return FormModules(ring).Mono(source, target)(
            integral,
            value_morphism=value_map,
            denominator_clearing=(self, ideal, scale),
        )

    @cached_method
    def inverse(self):
        r"""Return the inverse isometry."""
        codomain = self.codomain()
        if self._isometry_inverse_computation is not None:
            inverse = self._isometry_inverse_computation()
            target = codomain.Isom(self.domain())
            return target._from_inverse_computation(inverse, lambda: self)
        module_isomorphism = self._underlying_module_isomorphism
        if module_isomorphism is not None:
            target = codomain.Isom(self.domain())
            reverse = (
                codomain.module_category()
                .Core()
                .Mor(
                    codomain,
                    self.domain(),
                )
                ._from_known_inverse_pair(
                    module_isomorphism.inverse().forward(),
                    module_isomorphism.forward(),
                )
            )
            return target.element_class(target, reverse)
        if (
            self.domain().module_rank().is_finite()
            and codomain.module_rank().is_finite()
        ):
            from sage_extensions.rings.real import RR

            if codomain.base_ring() is RR:
                from sage_extensions.categories.modules.pure.modules import (
                    _represented_real_rref,
                )

                domain_labels = tuple(self.domain().module_generating_set())
                codomain_labels = tuple(codomain.module_generating_set())
                size = len(domain_labels)
                columns = tuple(
                    self(self.domain().module_generator(label)).to_vector()
                    for label in domain_labels
                )
                rows = tuple(
                    tuple(column(label) for column in columns)
                    + tuple(RR.one() if i == j else RR.zero() for j in range(size))
                    for i, label in enumerate(codomain_labels)
                )
                reduced, pivots = _represented_real_rref(rows, 2 * size, RR)
                assert pivots == tuple(range(size)), (
                    "a real lattice isometry must have an invertible coordinate matrix"
                )
                images = tuple(
                    self.domain().linear_combination(
                        {
                            label: reduced[i][size + j]
                            for i, label in enumerate(domain_labels)
                        }
                    )
                    for j in range(size)
                )
                return codomain.Isom(self.domain())(images)
            forward_matrix = _engine_matrix(_module_matrix(self))
            return codomain.Isom(self.domain())._isometry_from_column_matrix(
                forward_matrix.inverse()
            )
        return codomain.Isom(self.domain())(
            lambda label: self.lift(codomain.module_generator(label))
        )

    def __invert__(self):
        return self.inverse()

    def __pow__(self, exponent):
        r"""Return the ``exponent``-th power of this automorphism, by repeated squaring.

        The zeroth power is the identity isometry of the endomorphism set, not
        Sage's generic identity morphism, so powers compose with isometries.
        """
        assert self.domain() is self.codomain(), (
            f"{self} has no powers: its domain {self.domain()} is not its codomain {self.codomain()}"
        )
        exponent = int(exponent)
        base = self if exponent >= 0 else self.inverse()
        result = self.parent().identity()
        for bit in bin(abs(exponent))[2:]:
            result = result * result
            if bit == "1":
                result = result * base
        return result

    def __eq__(self, other) -> bool:
        if self is other:
            return True
        if not (
            isinstance(other, LatticeIsometryMethods)
            and other.domain() is self.domain()
            and other.codomain() is self.codomain()
        ):
            return False
        return other._engine_coordinate_matrix() == self._engine_coordinate_matrix()

    def __ne__(self, other) -> bool:
        return not self == other

    @cached_method
    def __hash__(self) -> int:
        r"""Hash the selected endpoints and the coordinate tensor's engine matrix.

        The key is the pair of endpoint identities together with the engine
        matrix of the type-(1,1) coordinate tensor in the selected framings --
        the value :meth:`__eq__` compares, so a hash and an equality test read
        one engine value rather than evaluating every generator image.  That
        value is not what ``repr`` states: every lattice isometry between one
        pair of endpoints renders the same, so a ``cached_method`` keyed on
        ``repr`` would answer every argument with the first cached value.
        ``Tensor._cache_key()`` stays available for Sage's own cache protocol;
        hashing does not read it.
        """
        return hash(
            (
                id(self.domain()),
                id(self.codomain()),
                self._engine_coordinate_matrix(),
            )
        )

    def _engine_coordinate_matrix(self):
        r"""The immutable engine matrix of this isometry in the selected framings.

        It is the coordinate tensor's own components, retained by the module
        owner, so equality and hashing read one engine value instead of
        raising every entry into an owned tensor.
        """
        coordinates = self.module_morphism()._framed_coordinate_morphism()
        if coordinates._engine_matrix_cache is None:
            _engine_matrix(coordinates)
        return coordinates._engine_matrix_cache

    def determinant(self):
        r"""Return the determinant of this automorphism/isometry tensor."""
        if self.domain().module_rank() != self.codomain().module_rank():
            raise ValueError(
                f"{self} has no determinant: its domain has rank {self.domain().module_rank()} and its codomain has rank {self.codomain().module_rank()}"
            )
        return _module_matrix(self).determinant()

    def __mul__(self, other):
        if (
            isinstance(other, LatticeIsometryMethods)
            and other.codomain() is self.domain()
        ):
            return self.parent().compose(self, other)
        return super().__mul__(other)

    def transport_isotropic_object(self, obj):
        r"""Transport a primitive isotropic subobject or flag along this isometry.

        A subobject \(\iota:I\hookrightarrow L\) goes to the image of
        \(g\circ\iota\); a flag goes to the flag of the images of its basis.
        """
        from sage_extensions.categories.isotropic_orbits import IsotropicFlag
        from sage_extensions.categories.modules.pure.modules import (
            ModuleSubobjects,
        )

        match obj in ModuleSubobjects(self.codomain().base_ring()):
            case True:
                inclusion = obj.inclusion()
                domain = inclusion.domain()
                basis = tuple(
                    self(inclusion(domain.module_generator(label)))
                    for label in domain.module_generating_set()
                )
                return self.codomain().primitive_isotropic_subobject(*basis)
            case False:
                return IsotropicFlag(
                    self.codomain(),
                    tuple(self(element) for element in obj.isotropic_basis()),
                    flag_type=obj.flag_type(),
                )

    @cached_method
    def invariant_lattice(self):
        r"""Return ``ker(self-id)`` as a formed subobject of the lattice."""
        if self.domain() is not self.codomain():
            raise ValueError(
                f"{self} has no invariant lattice: it is an isometry from {self.domain()} to {self.codomain()}, not an automorphism of one lattice"
            )
        lattice = self.domain()

        difference = lattice.module_category().Mor(lattice, lattice)(
            tuple(
                self(generator) - generator for generator in lattice.module_generators()
            )
        )
        return difference.kernel()

    @cached_method
    def formed_coinvariants(self):
        r"""Return ``(L^self)^perp`` as a formed subobject of ``L``.

        This is deliberately not called ``coinvariants``: module coinvariants
        are the quotient ``L/(self-1)L`` and are generally a different object.
        """
        return self.invariant_lattice().orthogonal_complement()

    @cached_method
    def primitive_extension(self):
        r"""Return the retained primitive extension cut out by this isometry.

        The two primitive sublattices are ``S = ker(self-id)`` and
        ``T = S^perp`` inside the ambient lattice.  The extension retains
        their inclusions, the finite-index map ``S direct-sum T -> L``, and
        its discriminant gluing.  Here ``T`` is the formed orthogonal
        complement; it is not the module quotient ``L/(self-id)L``.
        """
        if self.domain() is not self.codomain():
            raise ValueError(
                f"{self} cuts out no primitive extension: it is an isometry from {self.domain()} to {self.codomain()}, not an automorphism of one lattice"
            )
        from sage_extensions.categories.lattice_centralizers import (
            IsometryPrimitiveExtension,
        )

        return IsometryPrimitiveExtension(self)

    def centralizer_group(self):
        r"""Return ``Z_{O(L)}(self)`` through the owned primitive-extension data."""
        return self.primitive_extension().centralizer_group()

    def cyclotomic_summand(self, order):
        r"""Return ``ker Phi_d(self)`` as a primitive sublattice.

        Here ``d`` is ``order``.  The kernel of a module morphism into a
        torsion-free module is saturated, so no separate saturation step is
        needed.  If this isometry has finite order ``n``, the summands over
        divisors ``d`` of ``n`` span a finite-index sublattice and each is the
        intersection with the rational cyclotomic subspace ``V_{Phi_d}``.
        """
        if self.domain() is not self.codomain():
            raise ValueError(
                f"{self} has no cyclotomic summand ker Phi_{order}: it is an isometry from {self.domain()} to {self.codomain()}, not an automorphism of one lattice"
            )
        from sage.rings.polynomial.cyclotomic import cyclotomic_coeffs

        lattice = self.domain()
        ring = lattice.base_ring()
        coefficients = cyclotomic_coeffs(int(order), sparse=False)

        def image(label):
            iterate = lattice.module_generator(label)
            total = lattice.zero()
            for coefficient in coefficients:
                total = total + lattice.scalar_multiple(ring(int(coefficient)), iterate)
                iterate = self(iterate)
            return total

        evaluated = lattice.module_category().Mor(lattice, lattice)(
            {label: image(label) for label in lattice.module_generating_set()}
        )
        return evaluated.kernel()

    @cached_method
    def cyclotomic_decomposition(self, order):
        r"""Return the integral cyclotomic decomposition for this finite-order automorphism."""
        from sage_extensions.categories.lattice_centralizers import (
            CyclotomicDecomposition,
        )

        return CyclotomicDecomposition(self, order)

    @cached_method
    def polarized(self, polarization):
        r"""Retain an invariant nonzero polarization together with this automorphism."""
        from sage_extensions.categories.lattice_centralizers import (
            PolarizedEquivariantLattice,
        )

        return PolarizedEquivariantLattice(self, polarization)

    def equivariant_sublattice(self, sublattice):
        r"""Return this automorphism restricted to a stable represented sublattice."""
        from sage_extensions.categories.lattice_centralizers import (
            _restrict_isometry,
        )

        return _restrict_isometry(self, sublattice)

    def equivariant_isometry_to(self, other):
        r"""Return ``h`` with ``h*self = other*h`` when exactly decidable."""
        if (
            self.domain() is not self.codomain()
            or other.domain() is not other.codomain()
        ):
            raise ValueError(
                f"an equivariant isometry from {self} to {other} requires both to be "
                f"automorphisms of one lattice each, but they are maps "
                f"{self.domain()} -> {self.codomain()} and {other.domain()} -> {other.codomain()}"
            )
        source = self.domain()
        target = other.domain()
        if source is target and self == other:
            return source.O().one()
        mor = source.Isom(target)
        empty = mor.is_empty()
        if empty is True:
            return None
        if target.module_rank().is_finite() and target.is_definite():
            assert target.base_ring() is _owned_integers(), (
                f"cannot find an isometry h: {source} -> {target} with h*{self} = {other}*h: "
                f"the search runs over the finite orthogonal group of a definite lattice over ZZ, "
                f"and {target} is over {target.base_ring()}"
            )
            for candidate in mor:
                if candidate * self == other * candidate:
                    return candidate
            return None
        assert empty is False, (
            f"cannot find an isometry h: {source} -> {target} with h*{self} = {other}*h: "
            f"{target} is indefinite or of infinite rank, and whether {source} and {target} "
            f"are isometric at all could not be decided"
        )
        witness = mor.an_element()
        assert witness * self == other * witness, (
            f"cannot decide whether {self} and {other} are conjugate by an isometry "
            f"{source} -> {target}: the one isometry found, {witness}, does not satisfy "
            f"h*{self} = {other}*h, and no conjugacy classification exists for indefinite lattices"
        )
        return witness

    def equivariant_vector_orbit_decomposition(self, square):
        r"""Return exact centralizer orbits on vectors of the selected square."""
        from sage_extensions.categories.lattice_centralizers import (
            _equivariant_vector_orbit_decomposition,
        )

        return _equivariant_vector_orbit_decomposition(self, square)

    def equivariant_vector_orbit_representatives(self, square):
        r"""Return vector-orbit representatives under ``Z_{O(L)}(self)`` in the supported regime."""
        return self.equivariant_vector_orbit_decomposition(square).representatives()

    def equivariant_sublattice_orbit_decomposition(self, sublattices):
        r"""Return exact centralizer orbits on a finite stable family of sublattices."""
        from sage_extensions.categories.isotropic_orbits import _same_subobject
        from sage_extensions.categories.lattice_centralizers import (
            _equivariant_finite_orbit_decomposition,
            _transport_sublattice,
        )

        sublattices = tuple(sublattices)
        for sublattice in sublattices:
            self.equivariant_sublattice(sublattice)
        return _equivariant_finite_orbit_decomposition(
            self,
            sublattices,
            _transport_sublattice,
            _same_subobject,
        )

    def equivariant_flag(self, terms):
        r"""Return the represented nested flag of sublattices stable under this automorphism."""
        from sage_extensions.categories.lattice_centralizers import (
            EquivariantSublatticeFlag,
        )

        return EquivariantSublatticeFlag(self, terms)

    def equivariant_flag_orbit_decomposition(self, flags):
        r"""Return exact centralizer orbits on a finite stable family of equivariant flags."""
        from sage_extensions.categories.lattice_centralizers import (
            _equivariant_finite_orbit_decomposition,
            _same_equivariant_flag,
            _transport_equivariant_flag,
        )

        flags = tuple(flags)
        if any(flag.isometry() != self for flag in flags):
            raise ValueError(
                f"the flags {flags} are not all stable flags of {self}: some flag belongs to a different automorphism"
            )
        return _equivariant_finite_orbit_decomposition(
            self,
            flags,
            _transport_equivariant_flag,
            _same_equivariant_flag,
        )

    @cached_method
    def _discriminant_forward_morphism(self):
        r"""Return the induced module map on discriminant groups.

        For an isometry ``f: L -> M`` the map ``f^#: L^# -> M^#`` sends the
        dual basis vector ``e^s`` to the vector whose ``r``-th dual-basis
        coordinate is ``b_M(f e^s, m_r) = b_L(e^s, f^{-1} m_r)``, the
        ``e_s``-coordinate of ``f^{-1}(m_r)``.
        """
        source = self.domain().discriminant_group()
        target = self.codomain().discriminant_group()
        target_dual = target.projection().domain()
        target_dual_generators = target_dual.module_generators()
        inverse = ~self
        codomain = self.codomain()
        preimage_coordinates = tuple(
            inverse(codomain.module_generator(label)).to_vector()
            for label in codomain.module_generating_set()
        )
        images = {}
        for domain_label, label in zip(
            self.domain().module_generating_set(),
            source.module_generating_set(),
            strict=True,
        ):
            dual_image = sum(
                (
                    target_dual.scalar_multiple(
                        coordinates(domain_label),
                        target_dual_generators[target_position],
                    )
                    for target_position, coordinates in enumerate(preimage_coordinates)
                    if coordinates(domain_label)
                ),
                target_dual.zero(),
            )
            images[label] = target.projection()(dual_image)

        return source.module_category().Mor(source, target)(images)

    @cached_method
    def discriminant_isometry(self):
        r"""Return the induced isometry ``Disc(self): A_L -> A_M``.

        For ``f:L->M`` the map on duals is ``(f^{-1})^vee:L^vee->M^vee``.
        Passing to the cokernels of the correlation maps gives the finite-form
        isometry on discriminant modules.
        """

        forward = self._discriminant_forward_morphism()
        inverse = (~self)._discriminant_forward_morphism()
        return _torsion_form_isometry(
            forward,
            inverse,
            quadratic=self.domain().is_even(),
        )

    @cached_method
    def discriminant_morphism(self):
        r"""Return ``Disc(self)`` parented by ``O(A_L)`` for an automorphism.

        The discriminant action of an isometry of an integral lattice is its
        dual action on \(L^\#/L\), read in the dual basis: a class whose
        representative has coordinates \(x\) moves to the class of
        \(x\,(R^{-1})^t\), where \(R\) is the isometry's matrix in the
        lattice's framing.  That is the isometry's own matrix and nothing else,
        so an integral lattice whose frames differ by one change of basis
        writes the element out of it
        (:meth:`TorsionFormOrthogonalGroup.from_dual_action`); the route
        through the presented module maps, which presents two module morphisms
        per element, is what the other base rings take, where the dual basis is
        not the lattice's own, and what a form takes whose presentation names
        more generators than it has invariant factors
        (:meth:`TorsionFormOrthogonalGroup.carries_the_dual_action`).
        """
        if self.domain() is not self.codomain():
            raise ValueError(
                f"{self} induces no automorphism of a discriminant form: it is an isometry from {self.domain()} to {self.codomain()}, not an automorphism of one lattice"
            )
        form = self.domain().discriminant_group()
        group = form.orthogonal_group()
        if _engine_ring(form.base_ring()) is SageZZ and group.carries_the_dual_action():
            return group.from_dual_action(_engine_row_action_matrix(self))
        return group.from_morphism(self.discriminant_isometry())

    def is_involution(self) -> bool:
        r"""Return whether this lattice automorphism satisfies ``self^2 = 1``."""
        match self.domain() is self.codomain():
            case False:
                return False
            case True:
                return self * self == self.parent().one()

    def cyclic_subgroup(self):
        r"""Return the literal subgroup ``<self> <= O(L)``."""
        if self.domain() is not self.codomain():
            raise ValueError(
                f"{self} generates no cyclic subgroup of an orthogonal group: it is an isometry from {self.domain()} to {self.codomain()}, not an automorphism"
            )

        return CyclicGroups()(self)

    def preserves_positive_cone(self) -> bool:
        r"""Return whether an isometry preserves a component of the positive cone.

        This character is defined here only for signature ``(1,n)``, where
        ``{v : b(v,v)>0}`` has exactly two components.  For one exact rational
        positive vector ``v``, the isometry preserves its component exactly
        when ``b(v,g(v))>0``.
        """
        if self.domain() is not self.codomain():
            raise ValueError(
                f"cannot ask whether {self} preserves the positive cone: it is an isometry from {self.domain()} to {self.codomain()}, not an automorphism of one lattice"
            )
        lattice = self.domain()
        if lattice.has_two_component_positive_cone() is not True:
            raise ValueError(
                f"cannot ask whether {self} preserves the positive cone of {lattice}: the "
                f"positive cone has two components only in signature (1,n) with n >= 1, "
                f"but {lattice} has signature {lattice.signature_pair()}"
            )

        rationals = lattice.base_ring().fraction_field()
        gram = lattice.gram_tensor().change_ring(rationals)
        vector = lattice_engines._rational_positive_vector(gram)
        image = _tensor_view(self).change_ring(rationals) * vector
        pairing = gram.contract(vector, image)
        if pairing == rationals.zero():
            raise ArithmeticError(
                f"the positive vector {vector} of {lattice} is orthogonal to its image {image} under {self}, which is impossible in signature (1,n)"
            )
        return bool(pairing > rationals.zero())

    @cached_method
    def centralizer_discriminant_image(self):
        r"""Return ``rho_L(Z_{O(L)}(self)) <= O(A_L)`` from native arithmetic.

        For an indefinite even lattice with non-scalar cyclotomic minimal
        polynomial and hermitian rank at least two, hermitian Miranda--Morrison
        theory computes the image directly.  For several cyclotomic
        components, their finite images are glued by stabilizing ``L/M``
        in ``A_M`` and descending to ``A_L = (L/M)^perp/(L/M)``.  In the
        other supported cases, the image is generated by the discriminant
        actions of the actual arithmetic centralizer generators.  For a
        unimodular lattice the image is the trivial group, independently
        of those generating algorithms.
        """
        if self.domain() is not self.codomain():
            raise ValueError(
                f"{self} has no centralizer in an orthogonal group: it is an isometry from {self.domain()} to {self.codomain()}, not an automorphism of one lattice"
            )
        lattice = self.domain()
        assert _engine_ring(lattice.base_ring()) is SageZZ, (
            f"the image of the centralizer of {self} in O(A_L) is computed only for ZZ-lattices, but {lattice} is over {lattice.base_ring()}"
        )
        if not lattice.module_rank().is_finite() or not lattice.is_nondegenerate():
            raise ValueError(
                f"the image of the centralizer of {self} in O(A_L) requires {lattice} to be a nondegenerate lattice of finite rank"
            )
        if lattice.is_unimodular():
            return lattice.discriminant_group().orthogonal_group().subgroup_on(())

        action = _engine_row_action_matrix(self).change_ring(SageZZ)
        minimal = action.minpoly()
        definite = lattice.is_definite()
        assert definite is True or definite is False, (
            f"whether {lattice} is definite is undecided: {definite}"
        )
        if (
            minimal.is_cyclotomic()
            and minimal.degree() >= 2
            and lattice.module_rank() > minimal.degree()
            and definite is False
        ):
            if not lattice.is_even():
                raise ValueError(
                    f"the image of the centralizer of {self} in O(A_L) is computed by hermitian Miranda--Morrison theory only for even lattices, but {lattice} is odd"
                )
            return _hermitian_miranda_morrison_image(self, action)

        if not minimal.is_cyclotomic():
            from sage.rings.infinity import Infinity

            order = self.module_morphism().multiplicative_order()
            if order == Infinity:
                raise ValueError(
                    f"the cyclotomic centralizer image of {self} requires "
                    "an isometry of finite order"
                )
            return self.cyclotomic_decomposition(
                order
            ).glued_centralizer_discriminant_image()

        representation = lattice.discriminant_representation()
        return representation.codomain().subgroup_on(
            tuple(
                representation(generator)
                for generator in self.centralizer_group().group_generators()
            )
        )


def _hermitian_miranda_morrison_image(isometry, action):
    r"""``rho_L(Z_{O(L)}(f))`` by native hermitian Miranda--Morrison theory ([BH23, Sec. 6, Thm 6.15]).

    The case is OSCAR ``image_centralizer_in_Oq``'s hermitian branch for
    indefinite lattices: ``L`` even, ``minpoly(f)`` a cyclotomic polynomial of
    degree at least two, hermitian structure of rank at least two.  ``action`` is ``f``
    in the engine row convention.
    """
    from sage_extensions.tensors import _hermitian_miranda_morrison

    lattice = isometry.domain()
    gram = _engine_component_matrix(lattice.gram_tensor()).change_ring(SageZZ)
    matrices, _order = _hermitian_miranda_morrison._centralizer_image_matrices(
        gram, action
    )
    form = lattice.discriminant_group()
    projection = lattice.discriminant_projection()
    dual = projection.domain()
    classes = tuple(
        projection(dual.module_generator(label))
        for label in dual.module_generating_set()
    )
    orthogonal_group = form.orthogonal_group()
    generators = []
    for matrix in matrices:
        forward = form.module_category().Mor(form, form)(
            {
                label: sum(
                    (
                        int(entry) * image
                        for entry, image in zip(row, classes, strict=True)
                    ),
                    form.zero(),
                )
                for label, row in zip(
                    form.module_generating_set(), matrix.rows(), strict=True
                )
            }
        )
        isometry_on_form = _torsion_form_isometry(
            forward,
            forward.inverse(),
            quadratic=True,
        )
        generators.append(orthogonal_group.from_morphism(isometry_on_form))
    return orthogonal_group.subgroup_on(tuple(generators))


LatticeIsometry = LatticeIsometryMethods


class LatticeMor(CategoricalMor):
    ElementMethods = LatticeMorphismMethods

    def __init__(self, mor_family, domain, codomain) -> None:
        domain.base_ring()
        lattices = domain.lattice_category()
        if domain not in lattices or codomain not in lattices:
            raise TypeError(
                f"no lattice morphisms from {domain} to {codomain}: both must be objects of {lattices}, but they lie in {domain.category()} and {codomain.category()}"
            )
        CategoricalMor.__init__(
            self,
            mor_family,
            domain,
            codomain,
        )

    def _element_constructor_(self, images, *, check=False):
        r"""Construct the lattice morphism; ``check=True`` runs its validators (``OWN-22``)."""
        morphism = self._morphism_from_images(images)
        morphism.validate_linearity(check=check)
        morphism.validate_form_preservation(check=check)
        return morphism

    def _morphism_from_images(self, images):
        if isinstance(images, (Map, CategoricalArrow)):
            if (
                images.domain() is not self.domain()
                or images.codomain() is not self.codomain()
            ):
                raise ValueError(
                    f"the morphism {images} goes from {images.domain()} to {images.codomain()}, so it is not a lattice morphism from {self.domain()} to {self.codomain()}"
                )
            if images.parent() is self:
                return images
            _refuse_foreign_arrow(
                self, images, "use the functor between the source and target categories"
            )
        if isinstance(images, dict):
            images = _labelled_generator_images(self.domain(), images)
        return self.element_class(self, images)

    def elementwise(self, function):
        if isinstance(function, (Map, CategoricalArrow)):
            return self(function)
        if not callable(function):
            raise TypeError(
                f"{function} cannot define a lattice morphism from {self.domain()} to {self.codomain()}: it is not a function of the elements of {self.domain()}"
            )
        source = self.domain()
        return self.element_class(
            self,
            lambda label: function(source.module_generator(label)),
        )

    @object_level
    @cached_method
    def identity(self):
        if self.domain() is not self.codomain():
            raise ValueError(
                f"there is no identity morphism from {self.domain()} to {self.codomain()}: they are different lattices"
            )
        identity = self.elementwise(lambda element: element)
        identity._preamble_lattice_identity = True
        return identity

    def _repr_(self):
        return f"LatticeMor({self.domain()}, {self.codomain()})"


class LatticeEmbeddingMor(CategoricalMor):
    ElementMethods = LatticeEmbeddingMethods

    def __init__(self, mor_family, domain, codomain, *, category=None) -> None:
        lattices = domain.lattice_category()
        if domain not in lattices or codomain not in lattices:
            raise TypeError(
                f"no lattice embeddings from {domain} to {codomain}: both must be objects of {lattices}, but they lie in {domain.category()} and {codomain.category()}"
            )
        CategoricalMor.__init__(
            self,
            mor_family,
            domain,
            codomain,
            category=category,
        )

    def _element_constructor_(self, images, *, check=False):
        r"""Construct the lattice embedding; ``check=True`` runs its validators (``OWN-22``)."""
        embedding = self._morphism_from_images(images)
        embedding.validate_linearity(check=check)
        embedding.validate_form_preservation(check=check)
        embedding.validate_injectivity(check=check)
        return embedding

    def _morphism_from_images(self, images):
        if isinstance(images, (Map, CategoricalArrow)):
            if (
                images.domain() is not self.domain()
                or images.codomain() is not self.codomain()
            ):
                raise ValueError(
                    f"the morphism {images} goes from {images.domain()} to {images.codomain()}, so it is not a lattice embedding of {self.domain()} into {self.codomain()}"
                )
            if images.parent() is self:
                return images
            _refuse_foreign_arrow(
                self, images, "use the functor between the source and target categories"
            )
        if isinstance(images, dict):
            images = _labelled_generator_images(self.domain(), images)
        return self.element_class(self, images)

    def elementwise(self, function):
        if isinstance(function, (Map, CategoricalArrow)):
            return self(function)
        if not callable(function):
            raise TypeError(
                f"{function} cannot define a lattice embedding of {self.domain()} into {self.codomain()}: it is not a function of the elements of {self.domain()}"
            )
        source = self.domain()
        return self.element_class(
            self,
            lambda label: function(source.module_generator(label)),
        )

    def super_categories(self):
        r"""Retain lattice morphisms and endpoint-admissible inherited monomorphisms.

        Only packets containing both endpoints contribute inherited Mor
        categories; a lattice embedding is not automatically a morphism in
        a packet whose objects exclude either endpoint.

        EXAMPLES::

            sage: L = Lattices(ZZ)("U")
            sage: E = L.Mono(L)
            sage: E.domain() is L and E.codomain() is L and len(E.super_categories()) >= 1
            True
            sage: all(C.domain_object() is L and C.codomain_object() is L for C in E.super_categories())
            True
            sage: identity = E.identity()
            sage: identity * identity == identity
            True
        """
        packet = self.base_category().category_packet()
        source = self.domain()
        target = self.codomain()
        inherited = [
            superpacket.Monos().Of(source, target)
            for superpacket in packet.super_packets()
            if source in superpacket.C() and target in superpacket.C()
        ]
        return [packet.Mors().Of(source, target), *inherited]

    def _repr_(self):
        return f"Emb({self.domain()}, {self.codomain()})"

    def _codomain_is_definite_over_integers(self) -> bool:
        r"""Whether the codomain is a definite ZZ-lattice of finite rank, whose square shells are finite.

        Over ``QQ`` a definite space has infinite square fibres (``x^2 + y^2 = 1``
        has the rational points ``(3/5, 4/5)``), so embeddings into it are not
        enumerated shell by shell.
        """
        target = self.codomain()
        return (
            target.base_ring() is _owned_integers()
            and target.module_rank().is_finite()
            and target.is_definite()
        )

    def _codomain_is_even_unimodular_indefinite(self) -> bool:
        target = self.codomain()
        if (
            target.base_ring() is not _owned_integers()
            or not target.module_rank().is_finite()
            or not target.is_nondegenerate()
        ):
            return False
        _signature = target.signature_pair()
        positive, negative = _signature.first(), _signature.second()
        return (
            positive > 0
            and negative > 0
            and target.is_even()
            and target.is_unimodular()
        )

    def even_overlattice_inclusions(self):
        r"""Return the finite even-overlattice sweep used by Nikulin existence."""
        return self.domain().even_overlattice_inclusions()

    @cached_method
    def _target_primitive_embedding_data(self):
        source = self.domain()
        target = self.codomain()
        if (
            _engine_ring(source.base_ring()) is not SageZZ
            or _engine_ring(target.base_ring()) is not SageZZ
            or not source.module_rank().is_finite()
            or not target.module_rank().is_finite()
            or not source.is_nondegenerate()
            or not target.is_nondegenerate()
            or source.module_rank() >= target.module_rank()
            or target.is_definite()
        ):
            return None
        return lattice_engines._oscar_lattices.target_primitive_embedding(
            source.gram_tensor(),
            target.gram_tensor(),
        )

    def _target_primitive_embedding(self):
        data = self._target_primitive_embedding_data()
        assert data is not None, (
            f"no primitive embedding of {self.domain()} into {self.codomain()} can be "
            f"constructed: this requires nondegenerate ZZ-lattices of finite rank with "
            f"the source of smaller rank and an indefinite target"
        )
        if data is False:
            raise ValueError(
                f"there is no primitive embedding of {self.domain()} into {self.codomain()}"
            )
        return self._reconstruct_target_primitive_embedding(data)

    @cached_method
    def _integral_embedding_factorization(
        self,
    ) -> tuple[LatticeEmbeddingMethods, CategoricalMor] | bool:
        r"""Find a finite overlattice factorization, or decide there is none.

        For nondegenerate ZZ endpoints of finite rank and an indefinite target,
        every embedding factors through an integral overlattice of its
        source followed by a primitive embedding into the target. The
        discriminant bilinear form supplies every such overlattice,
        including odd ones and the identity extension. Exhaust this finite
        family, using the existing target-specific primitive decision in
        smaller rank and the integral Isom decision in equal rank.

        Return the actual source inclusion and the nonempty embedding or
        isometry set for its codomain, or ``False`` after finite exclusion.
        This private computation belongs to this Mor owner; its callers
        are the emptiness decision and witness selection below. It does
        not construct the final target transport merely to decide existence.
        See the saturation proof in ``docs/theory/hyperbolic-index.md``.
        """
        source, target = self.domain(), self.codomain()
        assert (
            source.base_ring() is _owned_integers()
            and target.base_ring() is _owned_integers()
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
            and target.is_nondegenerate()
            and not target.is_definite()
        ), (
            "the finite integral embedding factorization needs nondegenerate ZZ endpoints and an indefinite target"
        )
        if source.module_rank() > target.module_rank():
            return False
        for inclusion in source.integral_overlattice_inclusions():
            enlarged = inclusion.codomain()
            if enlarged.module_rank() == target.module_rank():
                isometries = enlarged.Isom(target)
                empty = isometries.is_empty()
                assert empty is True or empty is False, (
                    "the integral Isom decision must decide this nondegenerate finite-rank pair"
                )
                if empty is False:
                    return inclusion, isometries
            else:
                embeddings = enlarged.Emb(target)
                data = embeddings._target_primitive_embedding_data()
                assert data is not None, (
                    "the primitive embedding decision must cover this smaller-rank integral overlattice"
                )
                if data is not False:
                    return inclusion, embeddings
        return False

    def _reconstruct_target_primitive_embedding(self, data):
        target_prime_gram, source_prime_gram, embedding_matrix = data
        from sage_extensions.categories.lattices import Lattices

        source = self.domain()
        target = self.codomain()
        lattices = Lattices(source.base_ring())
        source_prime = lattices(source_prime_gram)
        target_prime = lattices(target_prime_gram)
        source_to_prime = source.Isom(source_prime).an_element()
        target_prime_to_target = target_prime.Isom(target).an_element()
        target_prime_generators = tuple(target_prime.module_generators())
        inclusion = source_prime.Emb(target_prime)(
            tuple(
                sum(
                    (
                        target_prime.scalar_multiple(
                            embedding_matrix[row, column],
                            target_prime_generators[row],
                        )
                        for row in range(int(target_prime.module_rank()))
                        if embedding_matrix[row, column]
                    ),
                    target_prime.zero(),
                )
                for column in range(int(source_prime.module_rank()))
            )
        )
        composed = target_prime_to_target * inclusion * source_to_prime
        embedding = self(
            tuple(
                composed(source.module_generator(label))
                for label in source.module_generating_set()
            )
        )
        embedding.validate_primitivity(check=False)
        return embedding

    def primitive_embedding_class_representatives(self, classification="emb"):
        r"""Return native Nikulin representatives of primitive-embedding classes.

        ``classification='sub'`` classifies primitive sublattices up to the
        actions of ``O(source)`` and ``O(target)``, whereas
        ``classification='emb'`` fixes the source marking pointwise and
        quotients by ``O(target)``. These are finite class representatives,
        not an enumeration of every embedding. The pinned genus/gluing
        construction produces embeddings into the specified target and
        retains the target isometries used to transport each gluing.

        EXAMPLES::

            sage: T = Lattices(ZZ)([[2]])
            sage: L = Lattices(ZZ)("U") + T
            sage: assert T.Emb(L).is_empty() is False
            sage: classes = T.Emb(L).primitive_embedding_class_representatives()
            sage: assert classes.is_empty() is False
            sage: assert all(j.domain() is T and j.codomain() is L for j in classes)
            sage: assert all(L.gram_tensor().pullback(j) == T.gram_tensor() for j in classes)
            sage: assert all(j.is_primitive() is True for j in classes)
        """
        if classification not in ("sub", "emb"):
            raise ValueError(
                f"classification={classification!r} is not a classification of primitive embeddings: use 'sub' (sublattices up to O(source)) or 'emb' (embeddings)"
            )
        source = self.domain()
        target = self.codomain()
        assert (
            _engine_ring(source.base_ring()) is SageZZ
            and _engine_ring(target.base_ring()) is SageZZ
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
            and target.is_nondegenerate()
            and source.module_rank() <= target.module_rank()
        ), (
            f"primitive embeddings of {source} into {target} are classified only for "
            f"nondegenerate ZZ-lattices of finite rank with rank(source) <= rank(target); "
            f"here the base rings are {source.base_ring()} and {target.base_ring()}"
        )
        from sage_extensions.categories.lattice_embeddings import (
            _primitive_embedding_class_representatives,
        )

        return _primitive_embedding_class_representatives(self, classification)

    def with_generator_images_in(self, candidates):
        r"""Return the finite subset whose basis images lie in ``candidates``.

        The source has a finite basis and is nondegenerate; candidates
        form a finite enumerated subset of the target with decidable
        pairing comparisons. Exhaust the finite product of candidate
        images and retain the maps satisfying the Gram equations.
        Nondegeneracy makes these maps injective. The returned set
        subobject retains its inclusion into this embedding space.

        Further decidable conditions can filter its finite enumerated
        ``domain()`` and decide emptiness by exhaustion. This decides
        only the supplied finite search. Excluding every embedding needs
        a bound guaranteed to contain one whenever it exists, including
        any extra conditions. No definiteness or countability of the
        target is needed for this finite construction.

        EXAMPLES::

            sage: U = Lattices(ZZ)("U")
            sage: C = finite_ordered_set((ZZ(-1), ZZ(0), ZZ(1)))
            sage: box = U.coordinate_subset(C)
            sage: bounded = U.Emb(U).with_generator_images_in(box.domain())
            sage: assert bounded.domain().cardinality() == cardinal(4)
            sage: assert bounded.inclusion().codomain() is U.Emb(U)
            sage: assert all(U.gram_tensor().pullback(j) == U.gram_tensor() for j in bounded.domain())
            sage: Z = Lattices(ZZ)(0)
            sage: empty = finite_ordered_set(())
            sage: assert Z.Emb(U).with_generator_images_in(empty).domain().cardinality() == cardinal(1)
            sage: assert U.Emb(U).with_generator_images_in(empty).domain().is_empty() is True

        The integral coefficient bound meets every target-isometry orbit,
        so a decidable invariant condition such as primitivity can be
        excluded by this finite search. Here every embedding has index
        two, and the primitive subset is empty::

            sage: T = U.twist(ZZ(2))
            sage: B = T.integral_embedding_coefficient_bound(U)
            sage: C = finite_ordered_set(tuple(ZZ(a) for a in range(-int(B), int(B) + 1)))
            sage: box = U.coordinate_subset(C)
            sage: bounded = T.Emb(U).with_generator_images_in(box.domain())
            sage: assert bounded.domain().is_empty() is False
            sage: primitive = bounded.domain().condition_set(lambda j: j.is_primitive())
            sage: assert primitive.is_empty() is True
            sage: assert all(j.domain() is T and j.codomain() is U for j in bounded.domain())
        """
        source = self.domain()
        target = self.codomain()
        assert source.module_rank().is_finite() and source.is_nondegenerate(), (
            f"finite generator-image search in {self} requires a finite nondegenerate source"
        )
        assert candidates in EnumeratedSets() and candidates.is_finite() is True, (
            f"finite generator-image search in {self} requires a finite enumerated candidate set"
        )
        points = tuple(candidates)
        assert all(target.is_parent_of(point) is True for point in points), (
            f"generator images for {self} must be elements of its target {target}"
        )
        gram = source.gram_tensor()
        rank = len(tuple(source.module_generators()))

        def embeddings():
            for images in product(points, repeat=rank):
                preserves = conjunction(
                    target.b(images[row], images[column]) == gram[row, column]
                    for row in range(rank)
                    for column in range(row, rank)
                )
                assert preserves is True or preserves is False, (
                    f"finite enumeration in {self} requires decidable pairing equations for {images}"
                )
                if preserves is True:
                    yield self(images)

        return self.power_set()(embeddings())

    def __iter__(self):
        r"""Enumerate isometric embeddings over ZZ or QQ in finite rank.

        The source is nondegenerate. For a definite integral target,
        enumerate its finite square shells. Otherwise use Sage's fair
        ``cantor_product`` of scalar enumerations for all generator images
        and retain precisely the form-preserving maps. Every candidate
        occurs after finitely many predecessors, including candidates with
        rational denominators or nonprimitive integral image. No ordering
        by geometric length is asserted for the indefinite case.

        This is an enumeration, not an emptiness decision: requesting the
        next embedding can run forever. In particular it is not a finite
        exclusion search for an extra predicate on the embeddings.

        In the definite integral case each source generator lands in the
        finite shell of target vectors having the same square.
        A depth-first placement is pruned by the
        pairings with generators already placed, so a complete placement
        preserves the form.  A form-preserving map into a definite lattice
        sends each vector \(x\) of the radical of the source to a vector with
        \(q=0\), which is zero; so every complete placement is injective when
        the source form is nondegenerate, and none is when it is degenerate.

        EXAMPLES::

            sage: U = Lattices(ZZ)("U")
            sage: S = U.twist(ZZ(2))
            sage: j = next(iter(S.Emb(U)))
            sage: assert U.gram_tensor().pullback(j) == S.gram_tensor()
            sage: assert j.index() == cardinal(2)
            sage: Q = Lattices(QQ)([[1]])
            sage: T = Lattices(QQ)([[QQ(1)/4]])
            sage: j = next(iter(T.Emb(Q)))
            sage: assert Q.q(j(T.module_generators()[0])) == QQ(1)/4
            sage: v = T.module_generators()[0]
            sage: positive = T.Emb(Q).condition_set(lambda f: f(v).to_vector()(Q.module_generating_set()[0]) > 0)
            sage: j = positive.an_element()
            sage: assert j(v) == Q.module_generators()[0] * (QQ(1)/2)
            sage: Z = Lattices(ZZ)(0)
            sage: assert len(tuple(Z.Emb(U))) == 1
        """
        source = self.domain()
        target = self.codomain()
        assert source.module_rank().is_finite() and target.module_rank().is_finite(), (
            f"enumerating embeddings {source} -> {target} requires finite ranks"
        )
        if source.module_rank() == cardinal(0):
            yield self(())
            return
        if source.module_rank() > target.module_rank():
            return
        if not self._codomain_is_definite_over_integers():
            assert target.base_ring() in (_owned_integers(), _owned_rationals()), (
                f"enumerating embeddings {source} -> {target} requires ZZ or QQ scalars"
            )
            assert source.is_nondegenerate(), (
                f"enumerating embeddings {source} -> {target} by pairing equations requires a nondegenerate source"
            )
            source_generators = tuple(source.module_generators())
            target_generators = tuple(target.module_generators())
            ring = target.base_ring()
            engine = _engine_ring(ring)
            width = len(target_generators)
            source_gram = source.gram_tensor()
            for coordinates in _engine_cantor_product(
                *([engine] * (len(source_generators) * width))
            ):
                images = tuple(
                    sum(
                        (
                            vector
                            * _owned_engine_element(
                                ring, coordinates[position * width + index]
                            )
                            for index, vector in enumerate(target_generators)
                        ),
                        target.zero(),
                    )
                    for position in range(len(source_generators))
                )
                if all(
                    target.b(images[row], images[column]) == source_gram[row, column]
                    for row in range(len(images))
                    for column in range(row, len(images))
                ):
                    yield self(images)
            return
        match source.is_nondegenerate():
            case False:
                return
        source_generators = tuple(source.module_generators())
        source_gram = source.gram_tensor()
        pools = tuple(
            tuple(target.vectors_of_square(source_gram[index, index]))
            for index in range(len(source_generators))
        )

        def assign(placed):
            position = len(placed)
            if position == len(source_generators):
                yield self(tuple(placed))
                return
            for candidate in pools[position]:
                if all(
                    target.b(placed[index], candidate) == source_gram[index, position]
                    for index in range(position)
                ):
                    yield from assign((*placed, candidate))

        yield from assign(())

    def _emptiness_decision(self) -> bool | None:
        r"""Decide emptiness of all embeddings, not just primitive ones.

        Embeddings between finite-dimensional spaces of equal dimension
        over a field are isometries. Over ZZ an
        embedding can have nontrivial finite index, and absence of an
        isometry or primitive embedding does not exclude such a map.

        For finite nondegenerate spaces over QQ, AA or RR,
        Witt cancellation gives ``Emb(S,T) != empty`` exactly when
        ``witt_index(T orthogonal_sum (-S)) >= dim(S)``. Indeed an embedding
        splits off ``S`` and ``S orthogonal_sum (-S)`` is hyperbolic. In
        the reverse direction, the anisotropic part of ``T - S``, together
        with its remaining hyperbolic planes, gives a complement of
        dimension ``dim(T)-dim(S)``; Witt cancellation gives the isometry.
        This is an emptiness decision, independent of any witness search.
        Over AA or RR, compute the equivalent criterion
        directly: both source inertia indices must be at most the
        corresponding target indices. This consumes the original endpoint
        nondegeneracy hypotheses without constructing a difference form
        and asking it to rediscover nondegeneracy.

        For finite-rank nondegenerate integral endpoints, the definite
        target uses finite shells; an indefinite target uses the finite
        integral-overlattice factorization below. Primitive absence alone
        is never used as general integral exclusion.

        EXAMPLES::

            sage: P = Lattices(QQ)([[1, 0], [0, 1]])
            sage: assert Lattices(QQ)([[2]]).Emb(P).is_empty() is False
            sage: assert Lattices(QQ)([[3]]).Emb(P).is_empty() is True
            sage: assert Lattices(AA)([[3]]).Emb(Lattices(AA)([[1, 0], [0, 1]])).is_empty() is False
            sage: assert Lattices(AA)([[-1]]).Emb(Lattices(AA)([[1, 0], [0, 1]])).is_empty() is True
            sage: U = Lattices(ZZ)("U")
            sage: S = U.twist(ZZ(2))
            sage: assert S.Isom(U).is_empty() is True
            sage: assert S.Emb(U).is_empty() is False
            sage: V = U.twist(ZZ(2))
            sage: W = U.twist(ZZ(4))
            sage: assert W.Isom(V).is_empty() is True
            sage: assert W.Emb(V).is_empty() is False
            sage: assert Lattices(ZZ)([[1]]).Emb(V).is_empty() is True
            sage: from sage_extensions.categories.sets.set_categories import NN, Sets
            sage: a = Sets().Mor(NN, QQ)(lambda n: QQ(1) + QQ(1)/QQ(2)**int(n))
            sage: x = RR.of_cauchy(a)
            sage: S = Lattices(RR).Nondegenerate()([[x, 0], [0, x]])
            sage: H = Lattices(RR).Nondegenerate()([[x, 0], [0, -x]])
            sage: assert S.Emb(H).is_empty() is True
            sage: assert H.Emb(S).is_empty() is True
            sage: T = Lattices(RR).Nondegenerate()([[4*x, 0], [0, 9*x]])
            sage: assert S.Emb(T).is_empty() is False
            sage: assert S.Isom(T).is_empty() is False
        """
        source = self.domain()
        target = self.codomain()
        if source.module_rank() == cardinal(0):
            return False
        if target.module_rank() == cardinal(0):
            return True
        if (
            (
                source.base_ring() in OwnedFields()
                or source.base_ring() is _owned_integers()
            )
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.module_rank() > target.module_rank()
        ):
            return True
        from sage_extensions.categories.rings.ring_foundation import (
            _owned_real_algebraic_numbers,
        )
        from sage_extensions.rings.real import RR

        if (
            source.base_ring()
            in (_owned_rationals(), _owned_real_algebraic_numbers(), RR)
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
            and target.is_nondegenerate()
        ):
            if source.base_ring() in (_owned_real_algebraic_numbers(), RR):
                source_signature = source.signature_pair()
                target_signature = target.signature_pair()
                return (
                    source_signature.first() > target_signature.first()
                    or source_signature.second() > target_signature.second()
                )
            difference = target + source.twist(-source.base_ring().one())
            return difference.witt_index() < _owned_integers()(
                source.module_rank().finite_value()
            )
        if self._codomain_is_definite_over_integers():
            for _embedding in self:
                return False
            return True
        if (
            source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.module_rank() == target.module_rank()
        ):
            match source.Isom(target).is_empty():
                case True if source.base_ring() in OwnedFields():
                    return True
                case False:
                    return False
                case _:
                    pass
        target_embedding_data = self._target_primitive_embedding_data()
        if target_embedding_data is not None and target_embedding_data is not False:
            return False
        if self._codomain_is_even_unimodular_indefinite():
            match source.is_even():
                case False:
                    return True
                case True:
                    _signature = self.codomain().signature_pair()
                    positive, negative = _signature.first(), _signature.second()
                    return not any(
                        inclusion.codomain().embeds_in_even_unimodular(
                            positive, negative
                        )
                        for inclusion in self.even_overlattice_inclusions()
                    )
        if (
            source.base_ring() is _owned_integers()
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
            and target.is_nondegenerate()
        ):
            return self._integral_embedding_factorization() is False
        return None

    def _real_embedding(self):
        r"""Construct a real embedding by matching exact diagonal signs.

        Both endpoints have finite nondegenerate forms. Their retained
        diagonalization isometries give orthogonal bases. Send a source
        basis vector of square ``a`` to an unused target basis vector of
        square ``b`` with the same sign, scaled by ``sqrt(a/b)``. No such
        vector exists exactly when the corresponding inertia inequality
        fails. Transport along the source inverse and return a map with
        the original source and target. RR signs are refined under the
        nonzero diagonal hypotheses. Isometries retain inverse matching
        and reciprocal scales instead of another matrix inversion.
        """
        from sage_extensions.rings.real import RR

        source = self.domain()
        target = self.codomain()
        ring = source.base_ring()
        if (
            isinstance(self, LatticeIsometryMor)
            and source.module_rank() != target.module_rank()
        ):
            raise ValueError(
                f"there is no isometry from {source} to {target}: the dimensions differ"
            )
        source_diagonalization = source.diagonalization()
        target_diagonalization = target.diagonalization()
        diagonal_source = source_diagonalization.domain()
        available = {1: [], -1: []}
        diagonal_target = target_diagonalization.domain()
        for label in diagonal_target.module_generating_set():
            vector = target_diagonalization(diagonal_target.module_generator(label))
            square = target.q(vector)
            sign = (
                ring._sign_of_nonzero(square)
                if ring is RR
                else (1 if square > ring.zero() else -1)
            )
            available[sign].append((label, vector, square))
        images = []
        inverse_images = {}
        for generator in diagonal_source.module_generators():
            square = diagonal_source.q(generator)
            sign = (
                ring._sign_of_nonzero(square)
                if ring is RR
                else (1 if square > ring.zero() else -1)
            )
            if not available[sign]:
                raise ValueError(
                    f"there is no lattice embedding of {source} into {target}"
                )
            label, vector, target_square = available[sign].pop()
            if ring is RR:
                ratio = ring._divide_by_nonzero(square, target_square)
                scale = ring._sqrt_of_positive(ratio)
            else:
                scale = (square / target_square).sqrt()
            images.append(vector * scale)
            if isinstance(self, LatticeIsometryMor):
                reciprocal = (
                    ring._divide_by_nonzero(ring.one(), scale)
                    if ring is RR
                    else ring.one() / scale
                )
                inverse_images[label] = source_diagonalization(generator) * reciprocal
        diagonal_embedding = diagonal_source.module_category().Mor(
            diagonal_source, target
        )(tuple(images))
        inverse = source_diagonalization.inverse()
        forward_images = tuple(
            diagonal_embedding(inverse(generator))
            for generator in source.module_generators()
        )
        if isinstance(self, LatticeIsometryMor):
            diagonal_inverse = diagonal_target.module_category().Mor(
                diagonal_target, source
            )(inverse_images)
            target_inverse = target_diagonalization.inverse()
            forward = source.module_category().Mor(source, target)(forward_images)
            backward = target.module_category().Mor(target, source)(
                tuple(
                    diagonal_inverse(target_inverse(generator))
                    for generator in target.module_generators()
                )
            )
            module_isomorphism = (
                source.module_category()
                .Core()
                .Mor(source, target)
                ._from_known_inverse_pair(
                    forward,
                    backward,
                )
            )
            return self.element_class(self, module_isomorphism)
        return self(forward_images)

    def an_element(self):
        r"""Construct an embedding through an applicable complete route.

        Over AA or RR, finite nondegenerate endpoints use
        exact diagonalization and matching signs, retaining the original endpoints. Isometries
        and primitive embeddings supply other affirmative cases;
        their absence does not eliminate finite-index embeddings over ZZ.
        Even-overlattice inclusions retain those nonprimitive candidates.
        Outside the classification routes, finite-rank nondegenerate-source
        spaces over ZZ or QQ use their complete embedding iterator. That
        search terminates when an embedding exists. For finite nondegenerate
        rational endpoints, the Witt-index emptiness decision first excludes
        the empty case, so this route terminates. Nondegenerate integral
        endpoints now use finite integral overlattices followed by primitive
        embeddings (or equal-rank isometries); the actual module maps are
        composed to retain the original source and target. A remaining ZZ
        search with degenerate target may run forever. Extra predicates
        need their own complete search or valid bound.

        EXAMPLES::

            sage: U = Lattices(ZZ)("U")
            sage: S = U.twist(ZZ(2))
            sage: j = S.Emb(U).an_element()
            sage: assert j.domain() is S and j.codomain() is U
            sage: assert U.gram_tensor().pullback(j) == S.gram_tensor()
            sage: assert j.index() == cardinal(2)
            sage: T = Lattices(QQ)([[QQ(1)/4]])
            sage: V = Lattices(QQ)([[1, 0], [0, 1]])
            sage: j = T.Emb(V).an_element()
            sage: assert V.gram_tensor().pullback(j) == T.gram_tensor()
            sage: A = Lattices(AA)([[3, 1], [1, -2]])
            sage: B = Lattices(AA)([[1, 0, 0], [0, 2, 0], [0, 0, -1]])
            sage: j = A.Emb(B).an_element()
            sage: assert j.domain() is A and j.codomain() is B
            sage: assert B.gram_tensor().pullback(j) == A.gram_tensor()
            sage: P = Lattices(AA)([[1, 0], [0, 1]])
            sage: H = Lattices(AA)([[1, 0], [0, -1]])
            sage: P.Emb(H).an_element()  # doctest: +ELLIPSIS
            Traceback (most recent call last):
            ...
            ValueError: there is no lattice embedding of ... into ...
            sage: Z = Lattices(QQ)(0)
            sage: assert Z.Emb(V).is_empty() is False
            sage: assert Z.Emb(V).an_element().domain() is Z
            sage: assert V.Emb(Z).is_empty() is True
            sage: P = U.twist(ZZ(2))
            sage: S = U.twist(ZZ(4))
            sage: j = S.Emb(P).an_element()
            sage: assert j.domain() is S and j.codomain() is P
            sage: assert P.gram_tensor().pullback(j) == S.gram_tensor()
            sage: assert j.index() == cardinal(2)
        """
        if self.domain().module_rank() == cardinal(0):
            return self(())
        if self.codomain().module_rank() == cardinal(0):
            raise ValueError(
                f"there is no lattice embedding of {self.domain()} into {self.codomain()}"
            )
        if self._codomain_is_definite_over_integers():
            for embedding in self:
                return embedding
            raise ValueError(
                f"there is no lattice embedding of {self.domain()} into {self.codomain()}"
            )
        source = self.domain()
        target = self.codomain()
        from sage_extensions.categories.rings.ring_foundation import (
            _owned_real_algebraic_numbers,
        )
        from sage_extensions.rings.real import RR

        if (
            source.base_ring() in (_owned_real_algebraic_numbers(), RR)
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
            and target.is_nondegenerate()
        ):
            return self._real_embedding()
        if (
            source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.module_rank() == target.module_rank()
            and (
                source.base_ring() in OwnedFields()
                or source.Isom(target).is_empty() is False
            )
        ):
            isometry = source.Isom(target).an_element()
            return self(
                tuple(
                    isometry(source.module_generator(label))
                    for label in source.module_generating_set()
                )
            )
        target_embedding_data = self._target_primitive_embedding_data()
        if target_embedding_data is not None and target_embedding_data is not False:
            return self._target_primitive_embedding()
        if self._codomain_is_even_unimodular_indefinite():
            if self.is_empty():
                raise ValueError(
                    f"there is no lattice embedding of {self.domain()} into {self.codomain()}"
                )
            _signature = self.codomain().signature_pair()
            positive, negative = _signature.first(), _signature.second()
            for inclusion in self.even_overlattice_inclusions():
                overlattice = inclusion.codomain()
                if not overlattice.embeds_in_even_unimodular(positive, negative):
                    continue
                primitive = overlattice.embed_in_even_unimodular(positive, negative)
                constructed = primitive.codomain()
                transport = constructed.Isom(self.codomain()).an_element()
                composed = transport * primitive * inclusion
                return self(
                    tuple(
                        composed(self.domain().module_generator(label))
                        for label in self.domain().module_generating_set()
                    )
                )
            raise ArithmeticError(
                f"Nikulin's criterion says {self.domain()} embeds into the even unimodular "
                f"lattice {self.codomain()}, but no even overlattice of {self.domain()} "
                f"yielded a primitive embedding"
            )
        if (
            source.base_ring() is _owned_integers()
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
            and target.is_nondegenerate()
        ):
            factorization = self._integral_embedding_factorization()
            if factorization is False:
                raise ValueError(
                    f"there is no lattice embedding of {source} into {target}"
                )
            inclusion, embeddings = factorization
            primitive = embeddings.an_element()
            composite = primitive.module_morphism() * inclusion.module_morphism()
            embedding = self.element_class(self, composite)
            embedding.validate_linearity(check=False)
            embedding.validate_form_preservation(check=False)
            embedding.validate_injectivity(check=False)
            return embedding
        if (
            source.base_ring() in (_owned_integers(), _owned_rationals())
            and source.module_rank().is_finite()
            and target.module_rank().is_finite()
            and source.is_nondegenerate()
        ):
            if (
                source.base_ring() is _owned_rationals()
                and self._emptiness_decision() is True
            ):
                raise ValueError(
                    f"there is no lattice embedding of {source} into {target}"
                )
            for embedding in self:
                return embedding
            raise ValueError(f"there is no lattice embedding of {source} into {target}")
        assert False, (
            f"cannot construct an embedding of {self.domain()} into {self.codomain()}: "
            f"embeddings are constructed only into definite targets over ZZ, isometric targets of equal "
            f"rank, finite-dimensional spaces of equal dimension over fields, indefinite targets OSCAR classifies, and even unimodular indefinite "
            f"targets, or searched exhaustively in finite rank over ZZ and QQ with nondegenerate source; "
            f"{self.domain()} -> {self.codomain()} meets none of these hypotheses"
        )


def _orthogonal_group_is_finite_by_theorem(lattice) -> bool:
    r"""Whether a cited theorem places ``O(L) = Aut(L)`` among the finite groups (``CON-07``).

    The decision reads the base ring, the rank, the signature and the square
    class of the determinant; it never computes the group.  The routed cases:

    - ``L`` a definite lattice of finite rank over ``ZZ``.  For positive
      definite ``L`` this is ``lean-categories``
      ``LeanCategories/Lattices/Valued/Mass.lean:41``, ``orthogonalGroup_finite``.
      A negative definite ``L`` has the positive definite sign twist ``L(-1)``,
      the same module with form ``-b``; an automorphism preserves ``b`` exactly
      when it preserves ``-b``, so ``O(L) = O(L(-1))`` is the same group.
    - ``L`` of rank 2 over ``ZZ`` with ``-det G`` a nonzero square in ``QQ``.
      C. O'Sullivan, *Topographs for binary quadratic forms and class numbers*,
      arXiv:2408.14405v3, Section 8.1, Corollary 8.2 (p. 29), with
      ``Aut(q) := {M in SL(2, Z) : q|M = q}`` for ``q = [a, b, c]`` of
      discriminant ``D = b^2 - 4ac``: "Let q be a primitive form of
      discriminant D. Then Aut(q) = {±I} for D a nonzero square or D < -4."
      The same section notes ``Aut(lambda q) = Aut(q)``, so primitivity is no
      restriction.  The form of ``L`` is ``q = [g_11, 2 g_12, g_22]``, so
      ``D = -4 det G``, and ``D`` is a nonzero square exactly when ``-det G``
      is one.  Hence ``SO(L) = Aut(q) = {1, -1}``.  The determinant
      ``O(L) -> {1, -1}`` is a group morphism with kernel ``SO(L)``, so
      ``[O(L) : SO(L)] <= 2`` and ``O(L)`` has order at most 4; for the
      hyperbolic plane ``U``, ``O(U) = {1, -1, swap, -swap}``.  The
      ``lean-categories`` statement is not yet formalized.

    Definite lattices over ``QQ`` are not routed: ``O(x^2 + y^2)`` over ``QQ``
    contains the rotation with cosine ``3/5`` and sine ``4/5``, of infinite
    order.  A rank-2 indefinite ``ZZ``-lattice with ``-det G`` not a square is
    not routed either; its group is infinite by Pell's equation, whose
    solvability has no opened source here.
    """
    if (
        _engine_ring(lattice.base_ring()) is not SageZZ
        or not lattice.module_rank().is_finite()
    ):
        return False
    from sage_extensions.categories.lattices import RootLattices

    if lattice in RootLattices():
        return True
    if lattice.module_rank() == 2:
        minus_determinant = lattice_engines._binary_form_discriminant(lattice)
        if minus_determinant != 0 and minus_determinant.is_square():
            return True
    return lattice.is_definite()


def _summandwise_isometry(source, target):
    r"""The column action ``W`` with ``W~ target W == source`` found summand by summand, ``False``, or ``None``.

    Both positive definite Grams are split into indecomposable summands
    (``indecomposable_summand_bases``); the decomposition is unique (Eichler),
    so an isometry exists exactly when the summands match in isometric
    pairs, and it is assembled from one PARI ``qfisom`` per matched pair
    (Plesken-Souvignier on that summand's short vectors only). ``None``
    means a decomposition is not decided, and the caller searches the whole
    Gram.
    """
    source_summands = indecomposable_summand_bases(source)
    target_summands = indecomposable_summand_bases(target)
    if source_summands is None or target_summands is None:
        return None
    if len(source_summands) == 1 and len(target_summands) == 1:
        return None
    if len(source_summands) != len(target_summands):
        return False
    unmatched = list(range(len(target_summands)))
    source_columns = []
    target_columns = []
    for source_basis in source_summands:
        source_gram = source_basis * source * source_basis.transpose()
        for position in unmatched:
            target_basis = target_summands[position]
            if target_basis.nrows() != source_basis.nrows():
                continue
            target_gram = target_basis * target * target_basis.transpose()
            witness = pari(target_gram).qfisom(pari(source_gram))
            if witness:
                local = engine_matrix(SageZZ, witness.sage())
                if local.transpose() * target_gram * local != source_gram:
                    local = local.inverse()
                assert local.transpose() * target_gram * local == source_gram, (
                    "the qfisom witness does not carry one summand form to the other"
                )
                unmatched.remove(position)
                source_columns.extend(source_basis.rows())
                target_columns.extend((local.transpose() * target_basis).rows())
                break
        else:
            return False
    source_change = engine_matrix(SageZZ, source_columns).transpose()
    target_change = engine_matrix(SageZZ, target_columns).transpose()
    return target_change * source_change.inverse()


def _minimal_shell(gram):
    r"""The minimum and the number of minimal vectors of the positive definite ``gram``.

    An isometry carries the minimal vectors of one form onto those of the
    other, so two forms with different pairs are not isometric. The
    definite-lattice engine enumerates the minimal opposite pairs with
    exact rational arithmetic. This separates
    nonisometric forms before ``qfisom`` enumerates all vectors up to the
    largest diagonal entry.
    """
    from sage_extensions.categories.definite_lattices import _minimal_vectors

    vectors = _minimal_vectors(gram)
    vector = vectors[0]
    return vector * gram * vector, 2 * len(vectors)


@cached_function
def _definite_isometry_matrix(domain_gram, codomain_gram, sign):
    r"""The column-action isometry ``W`` with ``W~ codomain W == domain``, or ``False``.

    The search depends only on the two immutable Gram matrices, so it is run
    once per pair for every lattice object carrying them.

    Both Grams are divided by their scalar content before the search.  An
    integral change of basis preserves that content: every entry of
    ``W~ G W`` is an integral combination of the entries of ``G``, and ``W``
    is unimodular, so each content divides the other, and isometric forms
    have equal content.  Unequal contents therefore decide non-isometry.  For
    equal nonzero content ``c`` the equation
    ``W~ (codomain/c) W == domain/c`` is ``W~ codomain W == domain`` over
    ``ZZ``, so the witness of the normalized pair is already the witness of
    the supplied pair, on the supplied bases.  The division is what lets the
    search run at all: PARI's ``qfisom`` converts its arguments to machine
    integers (``t_INT-->long``), so a Gram with a large minimal vector has no
    decided isometry until its content is removed.
    """
    from sage.quadratic_forms.quadratic_form import QuadraticForm

    from sage.libs.pari import pari

    content = domain_gram.gcd()
    if content != codomain_gram.gcd():
        return False
    if content == 0:
        source_form = domain_gram
        target_form = codomain_gram
    else:
        source_form = (domain_gram / content).change_ring(SageZZ)
        target_form = (codomain_gram / content).change_ring(SageZZ)
    source_pari = pari(2 * sign * source_form)
    target_pari = pari(2 * sign * target_form)
    source_transformation = source_pari.qflllgram()
    target_transformation = target_pari.qflllgram()
    reduced_source = (
        source_transformation.mattranspose() * source_pari * source_transformation
    ).sage()
    reduced_target = (
        target_transformation.mattranspose() * target_pari * target_transformation
    ).sage()
    if reduced_source == reduced_target:
        transformation = (
            target_transformation.sage() * source_transformation.sage().inverse()
        )
    elif _minimal_shell(reduced_source) != _minimal_shell(reduced_target):
        transformation = False
    else:
        transformation = _summandwise_isometry(reduced_source, reduced_target)
        if transformation is None:
            reduced_source_form = QuadraticForm(SageZZ, reduced_source)
            reduced_target_form = QuadraticForm(SageZZ, reduced_target)
            transformation = reduced_target_form.is_globally_equivalent_to(
                reduced_source_form, return_matrix=True
            )
        if transformation is not False:
            transformation = (
                target_transformation.sage()
                * transformation
                * source_transformation.sage().inverse()
            )
    if transformation is False:
        return False
    if (
        abs(transformation.det()) != 1
        or transformation.transpose() * codomain_gram * transformation != domain_gram
    ):
        raise ArithmeticError(
            "the definite-isometry witness fails the integral form equation"
        )
    transformation.set_immutable()
    return transformation


@cached_function
def _definite_automorphisms(gram):
    r"""``|O(L)|`` and row-action generators for the positive definite integral Gram ``gram``.

    PARI's ``qfauto`` (PARI 2.17 manual, ``qfauto``) enumerates the vectors
    up to the largest diagonal entry of the form it is given, which for
    ``E_8 + <2n>`` is every ``E_8`` vector of norm up to ``2n``. The Gram is
    first split into its indecomposable orthogonal summands
    (``indecomposable_summand_bases``), each in an LLL-reduced basis. The
    decomposition into indecomposables is unique (Eichler), so
    ``O(L)`` is the product over isometry classes of blocks of the wreath
    products ``O(B) wr S_k``: generated by each block's ``qfauto``
    generators and, for isometric blocks, the swaps by a ``qfisom``
    witness. When the summands are not decided, or there is one, a single
    ``qfauto`` call on the whole Gram decides it. The single-summand result
    may retain the original basis; this case reduces the Gram explicitly and
    conjugates the generators back: ``U^t G U = G_red`` identifies an
    automorphism ``h`` of ``G_red`` with ``U h U^-1`` of ``G``.
    Generators act on columns in PARI and are transposed to row actions.
    The group depends only on the Gram matrix, so it is computed once per
    Gram for every lattice object carrying it.
    """
    from sage.arith.misc import factorial

    if gram.nrows() == 0:
        return SageZZ.one(), ()
    gram = (gram / gram.gcd()).change_ring(SageZZ)
    summands = indecomposable_summand_bases(gram)
    if summands is None or len(summands) == 1:
        change = pari(gram).qflllgram().sage()
        reduced = change.transpose() * gram * change
        change_inverse = change.inverse()
        order_and_generators = pari(reduced).qfauto()
        return SageZZ(order_and_generators[0]), tuple(
            engine_matrix(
                SageZZ, change * generator.sage() * change_inverse
            ).transpose()
            for generator in order_and_generators[1]
        )
    change = engine_matrix(
        SageZZ, [row for basis in summands for row in basis.rows()]
    ).transpose()
    reduced = change.transpose() * gram * change
    blocks = []
    start = 0
    for basis in summands:
        blocks.append(tuple(range(start, start + basis.nrows())))
        start += basis.nrows()
    block_grams = tuple(
        reduced.matrix_from_rows_and_columns(block, block) for block in blocks
    )
    size = reduced.nrows()
    classes = []
    for position, block_gram in enumerate(block_grams):
        for members in classes:
            first = members[0]
            if block_grams[first].nrows() == block_gram.nrows():
                witness = pari(block_grams[first]).qfisom(pari(block_gram))
                if witness:
                    members.append((position, engine_matrix(SageZZ, witness.sage())))
                    break
        else:
            classes.append([position])
    order = SageZZ.one()
    column_generators = []
    for members in classes:
        first = members[0]
        first_block = blocks[first]
        order_and_generators = pari(block_grams[first]).qfauto()
        order *= SageZZ(order_and_generators[0]) ** len(members) * factorial(
            len(members)
        )
        for generator in order_and_generators[1]:
            local = generator.sage()
            embedded = identity_matrix(SageZZ, size)
            for row, source_row in enumerate(first_block):
                for column, source_column in enumerate(first_block):
                    embedded[source_row, source_column] = local[row, column]
            column_generators.append(embedded)
        for position, witness in members[1:]:
            block = blocks[position]
            if (
                witness.transpose() * block_grams[first] * witness
                == block_grams[position]
            ):
                forward = witness
            else:
                forward = witness.inverse()
            assert (
                forward.transpose() * block_grams[first] * forward
                == block_grams[position]
            ), "the qfisom witness does not carry one block form to the other"
            backward = forward.inverse()
            swap = identity_matrix(SageZZ, size)
            for index in first_block + block:
                swap[index, index] = 0
            for row, source_row in enumerate(first_block):
                for column, source_column in enumerate(block):
                    swap[source_row, source_column] = forward[row, column]
            for row, source_row in enumerate(block):
                for column, source_column in enumerate(first_block):
                    swap[source_row, source_column] = backward[row, column]
            column_generators.append(swap)
    change_inverse = change.inverse()
    generators = []
    for generator in column_generators:
        assert generator.transpose() * reduced * generator == reduced, (
            "a block generator does not preserve the reduced Gram"
        )
        original = change * generator * change_inverse
        generators.append(engine_matrix(SageZZ, original).transpose())
    return order, tuple(generators)


class LatticeIsometryMor(LatticeEmbeddingMor, CoreMor):
    r"""``Isom(L, M)``: the core Mor of ``Lattices(R)``, its isomorphisms being the isometries.

    It is ``Lattices(R).Core().Mor(L, M)`` (``_LatticeCore``), so
    ``O(L) = Aut(L)`` takes its group placement from the core owner
    (``CoreMor._vertex_group_placement``).  Its elements remain the lattice
    isometries (``LatticeIsometryMethods``), and its group computations are
    realized by Sage matrix groups.
    """

    ElementMethods = LatticeIsometryMethods

    @lazy_attribute
    def element_class(self) -> type:
        r"""The lattice isometry arrow type generated from ``LatticeIsometryMethods``, not ``CoreMor``'s isomorphism pair."""
        return self._generated_arrow_type()

    @property
    def ElementType(self) -> type:
        return self._generated_arrow_type()

    def core_category(self):
        return self.domain().lattice_category().Core()

    def _from_known_inverse_pair(self, forward, inverse):
        r"""The isometry whose forward arrow is ``forward``; its inverse is that of the isometry."""
        return self._from_inverse_computation(forward, lambda: inverse)

    def _from_inverse_computation(self, forward, inverse_computation):
        r"""Retain the core's forward lattice arrow and lazy inverse (``CoreMor``'s protected contract)."""
        base = self.core_category().base_category()
        assert _category_accepts_morphism(
            base, self.domain(), self.codomain(), forward
        ), f"{forward} is not a lattice morphism {self.domain()} -> {self.codomain()}"
        return self.element_class(
            self, forward, inverse_computation=inverse_computation
        )

    def __init__(self, mor_family, domain, codomain) -> None:
        category = CoreMor._vertex_group_placement(domain, codomain)
        if domain is codomain and _orthogonal_group_is_finite_by_theorem(domain):
            category = OwnedFiniteGroups()
        LatticeEmbeddingMor.__init__(
            self,
            mor_family,
            domain,
            codomain,
            category=category,
        )
        if domain is codomain:
            self._initialize_vertex_group()

    def _element_constructor_(self, images, *, check=False):
        r"""Construct the isometry; ``check=True`` runs its validators (``OWN-22``)."""
        isometry = self._morphism_from_images(images)
        isometry.validate_linearity(check=check)
        isometry.validate_form_preservation(check=check)
        isometry.validate_injectivity(check=check)
        isometry.validate_surjectivity(check=check)
        return isometry

    def _morphism_from_images(self, images):
        if isinstance(images, LatticeIsometryMethods):
            same_lattices = (
                images.domain() is self.domain()
                and images.codomain() is self.codomain()
            )
            if same_lattices and images.parent() is self:
                return images
            if same_lattices:
                _refuse_foreign_arrow(
                    self,
                    images,
                    "use the functor between the source and target categories",
                )
            images = self._generator_images_of_an_equal_copy(images)
        if isinstance(images, (Map, CategoricalArrow)):
            _refuse_foreign_arrow(
                self,
                images,
                "an isometry is given by its generator images, a function on elements or a "
                "matrix; the scalar extension of an isometry is its base_change",
            )
        if isinstance(images, dict):
            images = _labelled_generator_images(self.domain(), images)
        return self.element_class(self, images)

    def _generator_images_of_an_equal_copy(self, isometry):
        r"""Read an isometry of an equal copy of this arrow's lattices as generator images here.

        Two lattices with the same Gram matrix have the same coordinates for the same
        vector, so an isometry written in one names the same isometry of the other: its
        images of the framing's generators, read coordinate-wise, are the generator images
        this arrow is posed by.  That is the reading a caller of
        :meth:`discriminant_representation` is promised --- an isometry of ``L``, its
        matrix, or a form-preserving morphism of an equal copy --- and the reading
        ``IsotropicVectorReductionImage._coerced`` performs for a single vector.

        The equality of the Gram matrices is what makes the reading an isometry rather
        than a guess, and it is checked here: an isometry of a lattice with a different
        Gram matrix has coordinates that are not this lattice's, and is refused.
        """
        domain = self.domain()
        codomain = self.codomain()
        for lattice, other in (
            (domain, isometry.domain()),
            (codomain, isometry.codomain()),
        ):
            if other is lattice:
                continue
            if other.gram_tensor() != lattice.gram_tensor():
                raise ValueError(
                    f"the isometry {isometry} goes from {isometry.domain()} to "
                    f"{isometry.codomain()}, and {other} has a different Gram matrix from "
                    f"{lattice}: its coordinates are not an isometry of {lattice}, so it is "
                    f"not an isometry from {domain} to {codomain}"
                )
        source_labels = tuple(isometry.domain().module_generating_set())
        labels = tuple(domain.module_generating_set())
        if len(source_labels) != len(labels):
            raise ValueError(
                f"the isometry {isometry} is written over {len(source_labels)} generators of "
                f"{isometry.domain()}, and {domain} has {len(labels)}: their coordinates do "
                f"not correspond"
            )
        images = {}
        for source_label, label in zip(source_labels, labels, strict=True):
            image = isometry(isometry.domain().module_generator(source_label))
            images[domain.module_generator(label)] = codomain(
                [int(entry) for entry in image.to_vector()]
            )
        return images

    def super_categories(self):
        packet = self.base_category().category_packet()
        source = self.domain()
        target = self.codomain()
        inherited = [
            superpacket.Isos().Of(source, target)
            for superpacket in packet.super_packets()
            if source in superpacket.C() and target in superpacket.C()
        ]
        supers = [
            packet.Mors().Of(source, target),
            packet.Monos().Of(source, target),
            packet.Epis().Of(source, target),
            *inherited,
        ]
        if self.aut_family() is not None:
            supers.append(packet.Ends().Of(source))
            supers.extend(
                superpacket.Auts().Of(source)
                for superpacket in packet.super_packets()
                if source in superpacket.C()
            )
        return _distinct_supercategories(supers)

    @object_level
    @cached_method
    def identity(self) -> LatticeIsometryMethods:
        if self.domain() is not self.codomain():
            raise ValueError(
                f"there is no identity isometry from {self.domain()} to {self.codomain()}: they are different lattices"
            )
        return self(lambda label: self.domain().module_generator(label))

    def one(self):
        return self.identity()

    def ambient_lattice(self):
        r"""Return the lattice acted on by this orthogonal group."""
        return self.lattice()

    def contains(self, element) -> bool:
        r"""Return whether ``element`` is an isometry in this fixed orthogonal group."""
        return element in self

    identity_automorphism = identity

    def acting_group(self):
        r"""Return ``O(codomain)`` acting by postcomposition on this Mor."""
        return self.codomain().Aut()

    def _cardinality_decision(self):
        r"""``|Isom(L, M)|``, supplied to the ``Sets`` cardinality hook by this realization.

        ``O(L)`` is counted from its own data: the finite definite engine
        for definite ``L`` over ``ZZ`` and the rational rank-one equation;
        for other definite base-ring regimes no exact count is computed
        here (``CAT-01``); otherwise the
        integral matrix group generated by
        the selected generators of ``O(L)``, whose finiteness and order GAP
        decides.  A nonempty ``Isom(L, M)`` is a torsor under ``O(M)`` by
        postcomposition and has its cardinality; an empty one has none.
        When emptiness is undecided, the cardinality is not computed
        (``CAT-01``).
        """
        if self.domain() is self.codomain():
            if self.domain().module_rank() == 0:
                return cardinal(1)
            if self.domain().is_definite():
                return cardinal(int(self._engine_group().order()))
            generated = self._engine_subgroup_from_generators(
                tuple(self._computed_group_generators())
            )
            if generated.is_finite():
                return cardinal(int(generated.order()))
            return aleph(0)
        empty = self.is_empty()
        assert empty is True or empty is False, (
            f"cannot compute the cardinality of {self}: it is undecided whether "
            f"{self.domain()} and {self.codomain()} are isometric"
        )
        if empty:
            return cardinal(0)
        return self.acting_group().cardinality()

    def act(self, automorphism, isometry):
        r"""Postcompose an isometry by a codomain automorphism."""
        if automorphism.parent() is not self.acting_group():
            raise ValueError(
                f"{automorphism} cannot act on the isometries {self.domain()} -> "
                f"{self.codomain()} by postcomposition: it lies in {automorphism.parent()}, "
                f"not in the orthogonal group {self.acting_group()} of {self.codomain()}"
            )
        if element_parent(isometry) is not self:
            raise ValueError(
                f"{automorphism} acts by postcomposition only on isometries {self.domain()} -> {self.codomain()}, but {isometry} lies in {element_parent(isometry)}"
            )
        return self(
            lambda label: automorphism(isometry(self.domain().module_generator(label)))
        )

    def transporter(self, source, target):
        r"""Return an orthogonal transporter.

        For lattice vectors this is an exact orbit witness ``g(source)=target``.
        For two isometries in ``Isom(L,M)`` it retains the torsor operation
        ``g ∘ source = target``.  For two finite families of vectors of ``L``
        (elements of ``Sets().Mor(I, L)``, or of ``Sets().Mor(I, L x C)`` for
        coloured families) it is one ``g`` in ``O(L)`` with ``g o v = w o sigma`` for
        some colour-preserving bijection ``sigma`` of the index sets, or
        ``None`` when there is none; see ``coloured_vector_families`` for the
        computation and its spanning hypothesis.
        """
        lattice = self.codomain()
        if (
            self.domain() is lattice
            and element_parent(source) is lattice
            and element_parent(target) is lattice
        ):
            return self.vector_equivalence_witness(source, target)
        from sage_extensions.categories.coloured_vector_families import (
            _is_family_in,
            _transporter,
        )

        if _is_family_in(source, self.domain()) and _is_family_in(
            target, self.codomain()
        ):
            return _transporter(self, source, target)
        if element_parent(source) is not self or element_parent(target) is not self:
            raise ValueError(
                f"no transporter from {source} to {target} in {self}: they must be two vectors of "
                f"{lattice} (when L = M), a family of vectors of {self.domain()} and one of "
                f"{self.codomain()}, or two isometries {self.domain()} -> {self.codomain()}"
            )
        codomain = self.codomain()
        return self.acting_group()(
            lambda label: target(source.lift(codomain.module_generator(label)))
        )

    @cached_method
    def discriminant_image_reflection_lifts(self, fixed_vector=None):
        r"""Exhibit integral reflection lifts of an entire certified finite image.

        For an integral lattice of the form ``L=B(2)`` with ``B`` unimodular
        of odd rank and both signature indices at least two, use the
        square-four reflection vectors among the selected generators and
        their pairwise sums and differences. Every such reflection is
        integral: the pairing takes values in 2 ZZ, so 2 b(x,r)/b(r,r)
        is integral. The reflection constructor checks this admission.

        With no fixed vector the upper bound is O(A_L). With a primitive
        isotropic vector v it is the setwise stabilizer of {c,-c}, where
        c=[v/div(v)]. Retain only reflections orthogonal to v in that
        case; they fix v integrally. Their image is therefore contained
        in the actual unoriented line stabilizer image, which is contained
        in the upper bound by equivariance. Equality of the generated
        subgroup with the upper bound certifies the entire required image.
        No complement-extension or finite-image surjectivity is assumed.

        Return the integral lifts as an owned finite ordered set if
        equality is attained, and None otherwise. The latter leaves the
        original full integral construction in charge. This certificate
        is about the discriminant image, never generation of O(L) or
        its joint sign image.
        """
        from itertools import chain, combinations
        from sage.libs.gap.libgap import libgap
        from sage_extensions.categories.group.groups import (
            _element_to_engine,
            _gap_model,
        )

        lattice = self.domain()
        if (
            self.codomain() is not lattice
            or self is not lattice.O()
            or lattice.base_ring() is not _owned_integers()
        ):
            return None
        rank = int(lattice.module_rank())
        if (
            rank % 2 != 1
            or lattice.form_content() != 2
            or abs(lattice.determinant()) != 2**rank
        ):
            return None
        signature = lattice.signature_pair()
        if min(int(signature.first()), int(signature.second())) < 2:
            return None
        orthogonal = lattice.discriminant_group().O()
        engine = _gap_model(orthogonal)
        if fixed_vector is None:
            upper = engine
        else:
            assert fixed_vector.parent() is lattice
            assert fixed_vector.is_primitive() is True and fixed_vector.q() == 0
            c = lattice.divided_discriminant_class(fixed_vector)
            datum = libgap.Set(
                [
                    orthogonal._engine_abelian_element(c),
                    orthogonal._engine_abelian_element(-c),
                ]
            )
            upper = libgap.Stabilizer(engine, datum, libgap.OnSets)
        generated = libgap.TrivialSubgroup(engine)
        if generated == upper:
            return finite_ordered_set((self.one(),))
        basis = tuple(lattice.module_generators())
        lifts = []
        for root in chain(
            basis,
            (a + b for a, b in combinations(basis, 2)),
            (a - b for a, b in combinations(basis, 2)),
        ):
            if abs(root.q()) != 4 or (
                fixed_vector is not None and lattice.b(root, fixed_vector) != 0
            ):
                continue
            reflection = lattice.reflection(root)
            image = _element_to_engine(orthogonal, reflection.discriminant_morphism())
            assert image in upper
            if image in generated:
                continue
            lifts.append(reflection)
            generated = libgap.ClosureGroup(generated, image)
            if generated == upper:
                return finite_ordered_set(tuple(lifts))
        return None

    @cached_method
    def discriminant_image_lifts(self):
        r"""Integral isometries generating the exact discriminant image, not necessarily O(L)."""
        certified = self.discriminant_image_reflection_lifts()
        if certified is not None:
            return certified
        return finite_ordered_set(tuple(self.group_generators()))

    def discriminant_image(self):
        r"""Return the subgroup of O(A_L) that is the actual image of O(L)."""
        if self.domain() is not self.codomain():
            raise ValueError(
                f"the isometries {self.domain()} -> {self.codomain()} form no group, so they have no image in the orthogonal group of a discriminant form"
            )
        target = self.domain().discriminant_group().O()
        return target.subgroup(
            tuple(g.discriminant_morphism() for g in self.discriminant_image_lifts())
        )

    def discriminant_lift(self, automorphism):
        r"""Return ``g in O(L)`` inducing ``automorphism`` on ``A_L``, or ``None``.

        The image of ``O(L) -> O(A_L)`` is finite, but already for the
        Enriques coinvariant lattice its order (~5*10^13) exceeds every
        listing bound, so the image is never enumerated.  Starting from the
        known arithmetic generators of ``O(L)``, the generated image is
        handed to GAP, whose stabilizer-chain machinery decides membership
        and factors ``automorphism`` as a word in the selected generator
        images exactly when it lies in the image.  The word evaluates in the
        selected generators of ``O(L)`` to the lift, which is then checked
        once against ``rho_L`` itself; the answer is ``None`` exactly when
        the automorphism is not induced by ``O(L)``, and an engine
        inconsistency raises ``ArithmeticError`` instead of returning a wrong
        element.
        """
        if self.domain() is not self.codomain():
            raise ValueError(
                f"cannot lift {automorphism} to an isometry {self.domain()} -> "
                f"{self.codomain()}: lifts along O(L) -> O(A_L) require an orthogonal group "
                f"O(L), and these are different lattices"
            )
        from sage_extensions.categories.group.groups import (
            _element_to_engine,
            _gap_model,
            _law_reversed,
        )

        lattice = self.domain()
        target = lattice.discriminant_group().orthogonal_group()
        automorphism = target(automorphism)
        generators = tuple(self.discriminant_image_lifts())
        section = self._discriminant_word_section()
        probe = _element_to_engine(target, automorphism)
        if probe not in section.gap_group:
            return None
        letters = section.letters_of(probe)
        if _law_reversed(target):
            letters = letters[::-1]
        lift = self.one()
        for index in letters:
            lift = lift * (
                generators[index - 1] if index > 0 else ~generators[-index - 1]
            )
        if lift.discriminant_morphism() != automorphism:
            raise ArithmeticError(
                f"the word-section lift of {automorphism} in O({lattice}) was checked against "
                f"rho_L and induces {lift.discriminant_morphism()}: the retained word section is "
                "inconsistent with the discriminant representation, so the lift cannot be trusted"
            )
        return lift

    @cached_method
    def _discriminant_word_section(self):
        r"""The generated discriminant image of ``O(L)`` with its word section.

        The section's factorization answers words in the positions of this
        group's selected exact discriminant-image lifts; retaining it avoids recomputing
        the stabilizer chain of the image subgroup on every lift.
        """
        from sage_extensions.categories.group.groups import (
            _element_to_engine,
            _gap_model,
        )
        from sage_extensions.categories.orthogonal_quotients import _GapWordSection

        lattice = self.domain()
        target = lattice.discriminant_group().orthogonal_group()
        images = [
            _element_to_engine(target, generator.discriminant_morphism())
            for generator in self.discriminant_image_lifts()
        ]
        return _GapWordSection(images, parent=_gap_model(target))

    def discriminant_orthogonal_group_generator_lifts(self):
        r"""Return lifts along ``rho_L: O(L) -> O(A_L)`` of the group generators of ``O(A_L)``.

        The family has the index set of the generating family
        ``O(A_L).group_generators()``; its value at a label is an isometry
        ``g`` of ``L`` with ``rho_L(g) = h`` for the generator ``h`` at that
        label, the lift :meth:`discriminant_lift` selects.  This is the operation of any
        lattice ``L`` whose discriminant representation is surjective; the
        hypothesis is asserted, generator by generator, before the family is
        returned.  When ``rho_L`` is not surjective, the group generators of
        ``O(A_L)`` do not all lie in ``rho_L(O(L))``, and lifts of elements of
        that image are :meth:`discriminant_lift` and
        :meth:`discriminant_factorization`.

        Owner ruling 2026-10-15: this lift is a research primitive on
        ``O(L)``, not part of the ``2U + K`` approximate-model assembly.
        """
        from sage_extensions.categories.sets.indexed_families import (
            finite_indexed_family,
        )

        assert self.domain() is self.codomain(), (
            f"lifts along O(L) -> O(A_L) need an orthogonal group O(L), but {self} is the set of "
            f"isometries {self.domain()} -> {self.codomain()} between different lattices"
        )
        lattice = self.domain()
        generators = lattice.discriminant_group().orthogonal_group().group_generators()
        labels = generators.index_set()
        lifts = {
            label: self.discriminant_lift(generators.value(label)) for label in labels
        }
        for label, lift in lifts.items():
            assert lift is not None, (
                f"cannot lift {generators.value(label)} along O(L) -> O(A_L) for L = {lattice}: it "
                f"is a group generator of O(A_L) that is not induced by any isometry generated by "
                f"the known group generators of O(L), so O(L) -> O(A_L) is not known to be surjective"
            )
        return finite_indexed_family(
            labels,
            lambda label: lifts[label],
            description=lambda lattice=lattice: (
                f"lifts along O(L) -> O(A_L) of the group generators of O(A_L), L = {lattice}"
            ),
        )

    def discriminant_factorization(self, isometry):
        r"""Return the point ``(s, l)`` with ``g = s l``, ``s`` stable and ``rho_L(l) = rho_L(g)``.

        Let ``rho_L: O(L) -> O(A_L)`` be the discriminant representation and
        ``1 -> ker(rho_L) -> O(L) -> rho_L(O(L)) -> 1`` its exact sequence.
        For ``g`` in ``O(L)``, ``l`` is the lift of ``rho_L(g)`` that
        :meth:`discriminant_lift` selects, and ``s = g l^{-1}``.  Since
        ``rho_L`` is a homomorphism, ``rho_L(s) = 1``, so ``s`` lies in the
        stable orthogonal group ``ker(rho_L)``; ``g = s l`` holds by the
        definition of ``s``.  The selected lift is a set section of
        ``O(L) ->> rho_L(O(L))``, not a group splitting, so ``g |-> (s, l)``
        is a bijection of underlying sets and not a homomorphism.

        The result is a point of the product of the underlying sets of
        ``ker(rho_L)`` and ``O(L)`` (``CON-15``), in that order; it is
        defined for every lattice ``L`` whose known group generators of
        ``O(L)`` generate a group with image ``rho_L(O(L))``.

        Owner ruling 2026-10-15: this factorization is a research primitive
        on ``O(L)``.
        """
        assert self.domain() is self.codomain(), (
            f"the factorization through O(L) -> O(A_L) needs an orthogonal group O(L), but {self} "
            f"is the set of isometries {self.domain()} -> {self.codomain()} between different lattices"
        )
        lattice = self.domain()
        isometry = self(isometry)
        lift = self.discriminant_lift(isometry.discriminant_morphism())
        assert lift is not None, (
            f"cannot factor {isometry} through O(L) -> O(A_L) for L = {lattice}: its image "
            f"{isometry.discriminant_morphism()} is not induced by any isometry generated by the "
            f"known group generators of O(L), so those generators do not generate O(L)"
        )
        stable = lattice.stable_orthogonal_group()
        return Sets().product((stable, self))((stable(isometry * ~lift), lift))

    def discriminant_preimage(self, subgroup, *, orbit_point=None):
        r"""Return ``rho_L^{-1}(subgroup)`` as a predicate subgroup of ``O(L)``.

        ``subgroup`` is a subgroup ``H`` of ``O(A_L)``, given with its
        inclusion ``H -> O(A_L)``.  The preimage is cut out of ``O(L)`` by the
        one predicate ``rho_L(g) in H``.

        The result's name states that condition and names ``H`` as ``H`` names
        itself, through its own ``description()``: a preimage is a subgroup
        built from a subgroup, so the subgroup is not rendered into the name,
        and the sentence is formed when the name is read, not while the
        preimage is built.

        With ``orbit_point`` --- a finite set of classes of ``A_L``, such as
        the four classes of a 2-dimensional subspace, whose stabilizer in
        ``O(A_L)`` is ``subgroup`` --- the returned subgroup also carries a
        selected generating family, so that ``group_generators()`` answers
        instead of needing ``ker(rho_L)``'s own generators (which this library
        does not have: the arithmetic generating set of an indefinite
        lattice's orthogonal group is the open capability named by
        ``_MISSING_ARITHMETIC_GENERATING_SET``).

        The route replaces the two-factor description ``<lifts of H> .
        ker(rho_L)`` by one point stabilizer.  ``O(L)`` acts on ``A_L`` through
        ``rho_L``, so ``rho_L^{-1}(H)`` is the stabilizer of ``orbit_point`` in
        that action; and the stabilizer of a point of a transitive action is
        generated by Schreier generators, from generators of the group and a
        transversal of the orbit (Seress, *Permutation Group Algorithms*,
        Cambridge Tracts in Mathematics 152, Cambridge University Press, 2003,
        Lemma 4.2.1, p. 57: for ``H <= G = <S>`` and a right transversal ``R``
        of ``G`` mod ``H`` containing the identity, the set
        ``{r s \overline{rs}^{-1} | r in R, s in S}`` generates ``H``).

        The orbit and the transversal are read from the ``F_2`` model of
        :meth:`discriminant_point_orbit`; the Schreier family itself is the
        group layer's construction on the resulting pointed coset space
        (``FiniteGSets.pointed_orbit``, ``LeftCosetGSets.schreier_generating_morphism``),
        and Holt--Eick--O'Brien, *Handbook of Computational Group Theory*,
        Chapman & Hall/CRC, 2005, Section 4.1, p. 79, records that the
        Schreier generator of an orbit-tree edge is trivial by definition and
        need not be appended to the family --- the trivial members are those
        the orbit search itself identifies.
        """
        if self.domain() is not self.codomain():
            raise ValueError(
                f"the isometries {self.domain()} -> {self.codomain()} form no orthogonal group O(L), so {subgroup} has no preimage under O(L) -> O(A_L)"
            )
        target = self.domain().discriminant_group().orthogonal_group()
        assert subgroup.inclusion().codomain() is target, (
            f"{subgroup} has no preimage under O(L) -> O(A_L) for L = {self.domain()}: "
            f"it is a subgroup of {subgroup.inclusion().codomain()}, not of {target}"
        )
        character_data = {"discriminant_preimages": (subgroup,)}
        if orbit_point is None:
            return self.discriminant_representation().preimage_subgroup(
                subgroup,
                stated_clause=lambda: (
                    f"rho_L(g) lies in {_named_by_its_own_words(subgroup)}"
                ),
                character_data=character_data,
            )
        point = frozenset(orbit_point)
        model = _DiscriminantF2Model(self.domain().discriminant_group())
        if not point:
            raise ValueError(
                f"cannot take the preimage of {subgroup} as the stabilizer of an orbit point of "
                f"A_L for L = {self.domain()}: the supplied point is empty, and the stabilizer of "
                "the empty set is all of O(L), not a preimage of a proper subgroup"
            )
        for class_ in point:
            if class_ not in self.domain().discriminant_group():
                raise ValueError(
                    f"the supplied orbit point has a member {class_!r} that is not a class of "
                    f"A_L for L = {self.domain()}"
                )
        preimage = self.discriminant_representation().preimage_subgroup(
            subgroup,
            stated_clause=lambda: (
                f"rho_L(g) lies in {_named_by_its_own_words(subgroup)}"
            ),
            character_data=character_data,
        )
        _fix_selected_generating_morphism(
            preimage,
            lambda preimage: self._discriminant_point_stabilizer_morphism(
                preimage, point
            ),
            replace=True,
        )
        return preimage

    def discriminant_point_stabilizer(self, point):
        r"""Return ``rho_L^{-1}`` of the stabilizer of ``point`` in ``O(A_L)``, with generators.

        ``point`` is a finite set of classes of ``A_L``.  Its stabilizer in
        ``O(A_L)`` is the subgroup ``P`` this call takes the preimage of, so the
        result is ``{g in O(L) : g.point = point}`` --- Sterk's `G_e` on card
        `0125`, where ``point`` is `A_{U(2)}` inside `A_L` and ``P`` is the
        stabilizer of the decomposition `A_{U(2)} + A_{E8(-2)}`.  The
        generating family is the one :meth:`discriminant_preimage` selects from
        the point's orbit; the same subgroup is
        ``discriminant_preimage(P, orbit_point=point)`` when ``P`` is already in
        hand as a subgroup of ``O(A_L)``.

        **``P`` carries a generating family.**  ``P`` is described by the
        predicate that names it and generated by the engine's own setwise
        stabilizer of the point
        (``TorsionFormOrthogonalGroup.stabilizer_of_classes``: GAP's
        ``Stabilizer``, Holt--Eick--O'Brien, *Handbook of Computational Group
        Theory*, Chapman & Hall/CRC, 2005, Section 4.1, p. 79).  Both data are
        needed: the predicate decides membership of a single isometry, and the
        family is what every consumer of ``P`` that names its generators asks
        for.  A bare predicate is not enough, because ``O(A_L)`` is a finite
        group and this library's canonical free cover of a finite group is the
        one on *all* of its elements, so a generator request on a predicate
        subgroup of it filters an enumeration of the whole group -- the route
        that ``_joint_discriminant_image_gap`` (reached from
        ``_subgroup_isotropic_orbit_representatives`` through
        ``splitting_isometries``) exists to avoid.

        Neither ``|P|`` nor ``|orbit(point)|`` is asserted here; the consumers
        compute them (``|P| * |orbit| = |O(A_L)|`` is the index--stabilizer
        identity, read off two independent constructions in the tests).
        """
        form = self.domain().discriminant_group()
        orthogonal = form.orthogonal_group()
        point = frozenset(point)
        generated = orthogonal.stabilizer_of_classes(point)
        stabilizer = orthogonal.predicate_subgroup(
            lambda isometry: frozenset(isometry(class_) for class_ in point) == point,
            lambda: f"fixes the point {point} of A_L",
            generating_morphism=orthogonal.free_cover(
                tuple(generated.group_generators())
            ),
        )
        return self.discriminant_preimage(stabilizer, orbit_point=point)

    def discriminant_point_stabilizer_image_generators(self, point):
        r"""Return a small subfamily of ``rho_L^{-1}`` of ``point``'s stabilizer whose images generate it.

        ``point`` is a finite set of classes of ``A_L``, and ``P <= O(A_L)`` is
        its stabilizer.  The result is a subfamily of the Schreier family of
        :meth:`discriminant_point_stabilizer`, selected so that its images in
        ``O(A_L)`` generate ``P``: members are added, in the family's own
        order, exactly when the subgroup their images have generated so far
        does not already contain the next one's image, and the selection stops
        when that subgroup's order reaches ``|O(A_L)| / |orbit of point|``,
        which is ``|P|`` by the index-stabilizer identity.  The order is
        computed in ``O(A_L)``'s permutation representation on the classes of
        ``A_L``, through GAP.

        **What the result generates.**  Every member is an element of
        ``rho_L^{-1}(P)``, so the subfamily generates a subgroup ``H <=
        rho_L^{-1}(P)`` with ``rho_L(H) = P`` --- it maps onto the whole
        stabilizer.  It does *not* generate ``rho_L^{-1}(P)`` itself: that needs
        generators of ``ker rho_L`` as well, which this library does not have
        (``_MISSING_ARITHMETIC_GENERATING_SET``), and no member of the
        subfamily is claimed to lie outside the kernel's coset of ``H``'s
        stabilizer part.  A consumer that needs the preimage itself takes the
        whole family of :meth:`discriminant_point_stabilizer`.

        This is the form the lattice database can store: the Schreier family
        of the orbit has ``|S| * |orbit|`` members, and a card row needs a
        generating set of ``P``'s preimage part, not that family.  The family is
        therefore read one member at a time, in its own order
        (``_discriminant_point_stabilizer_members``): realizing it in order to
        select from it would cost ``|S| * |orbit|`` group elements whether or not
        the selection reaches them.
        """
        from sage.libs.gap.libgap import libgap
        from sage_extensions.categories.group.groups import (
            _element_to_engine,
            _gap_model,
        )
        from sage_extensions.categories.sets.finite_ordered_sets import (
            finite_ordered_set,
        )

        form = self.domain().discriminant_group()
        orthogonal = form.orthogonal_group()
        point = frozenset(point)
        orbit_points, orbit_words, augmentation = (
            self._discriminant_point_orbit_and_section(point)
        )
        orbit_size = int(len(orbit_points))
        order = int(orthogonal.cardinality())
        if order % orbit_size != 0:
            raise ArithmeticError(
                f"the orbit of {point} in A_L has {orbit_size} points, which does not divide "
                f"|O(A_L)| = {order}: the index-stabilizer identity fails, so the stabilizer's "
                "order is not the quotient and the selection below has no target"
            )
        target_order = order // orbit_size
        preimage = self.discriminant_point_stabilizer(point)
        image_of = preimage.preimage_morphism()
        ambient = _gap_model(orthogonal)
        one = self.one()
        selected = []
        images = []
        subgroup = None
        for candidate in self._discriminant_point_stabilizer_members(
            preimage, orbit_points, orbit_words, augmentation
        ):
            if candidate == one:
                continue
            image = _element_to_engine(orthogonal, image_of(candidate))
            if subgroup is not None and image in subgroup:
                continue
            selected.append(candidate)
            images.append(image)
            subgroup = libgap.Subgroup(ambient, images)
            if int(libgap.Size(subgroup)) == target_order:
                return finite_ordered_set(tuple(selected))
        raise ArithmeticError(
            f"the images of the whole Schreier family of {point} generate a subgroup of "
            f"order {0 if subgroup is None else int(libgap.Size(subgroup))} in O(A_L), not the "
            f"stabilizer's order {target_order}: the family's image is not the whole stabilizer, "
            "so no subfamily of it can be"
        )

    def discriminant_point_orbit(self, point):
        r"""Return the orbit of a finite set of classes of ``A_L`` under ``O(L)`` as a finite ``O(L)``-set.

        ``O(L)`` acts on its discriminant group through ``rho_L: O(L) ->
        O(A_L)``, and the orbit of a subspace is finite because ``O(A_L)`` is.
        The action is evaluated on the ``F_2`` model of ``A_L``
        (:class:`_DiscriminantF2Model`): one permutation of the classes per
        selected generator of ``O(L)``, and a search in bit masks.  For a
        subgroup ``P <= O(A_L)`` realized as the stabilizer of ``point``, the
        returned set's cardinality is the index ``[O(A_L) : P]``.

        The points of the returned ``O(L)``-set are the orbit's subspaces, each
        a finite set of classes of ``A_L``.
        """
        from sage_extensions.categories.group.g_sets import FiniteGSets

        if self.domain() is not self.codomain():
            raise ValueError(
                f"the isometries {self.domain()} -> {self.codomain()} form no orthogonal group O(L), "
                f"so they do not act on a subspace of A_L for L = {self.domain()}"
            )
        form = self.domain().discriminant_group()
        point = frozenset(point)
        for class_ in point:
            if class_ not in form:
                raise ValueError(
                    f"the orbit of {point} needs classes of A_L for L = {self.domain()}, but "
                    f"{class_!r} is not one"
                )
        return FiniteGSets(self).from_finite_orbits(
            (point,), self._discriminant_class_action()
        )

    @cached_method
    def _discriminant_class_action(self):
        r"""The action of ``O(L)`` on the classes of ``A_L``, read on the ``F_2`` model.

        The returned callable is the action ``(g, point) -> g.point`` for the
        orbit searches of this owner, with one permutation of the classes per
        selected generator of ``O(L)``.  A generator the map has not seen
        --- the group layer evaluates the selected cover's letters --- gets its
        permutation from the model on first use.
        """
        model = _DiscriminantF2Model(self.domain().discriminant_group())
        generators = tuple(self.group_generators())
        permutations = tuple(
            model.permutation_of(generator.discriminant_morphism())
            for generator in generators
        )
        by_identity = {
            id(isometry): permutation
            for isometry, permutation in zip(generators, permutations)
        }
        retained = list(generators)

        def action(element, point):
            permutation = by_identity.get(id(element))
            if permutation is None:
                permutation = model.permutation_of(element.discriminant_morphism())
                by_identity[id(element)] = permutation
                retained.append(element)
            return frozenset(
                model.point(
                    tuple(permutation[mask] for mask in model.coordinates(point))
                )
            )

        return action

    def _discriminant_point_orbit_and_section(self, point):
        r"""Return the orbit of ``point``, one transversal word per point, and the free cover.

        ``point`` is a finite set of classes of ``A_L``, and the walk is the group
        layer's one orbit search (``FiniteGSets._orbit_words``) in the ``F_2``
        model's action (:meth:`_discriminant_class_action`).  It records each
        reached point's word in the selected free cover and, without a transition
        table, nothing else.

        The table is what this leaves out, and it is the expensive part: one
        entry per (point, letter) pair, ``342 * 67 456 = 2.3e7`` of them on
        ``T_{Co}``.  A caller that reads a prefix of the Schreier family needs the
        points and their words; a letter's image at a point is evaluated when a
        member asks for it (:meth:`_discriminant_point_stabilizer_members`).
        """
        from sage_extensions.categories.group.g_sets import FiniteGSets

        augmentation = self.selected_group_resolution().augmentation()
        points, words = FiniteGSets(self)._orbit_words(
            (point,), self._discriminant_class_action(), augmentation
        )
        return tuple(points), tuple(words), augmentation

    def _discriminant_point_stabilizer_members(
        self, preimage, orbit_points, orbit_words, augmentation
    ):
        r"""Yield the members of the Schreier family that presents ``preimage``, in its order.

        ``preimage`` is ``rho_L^{-1}(H)`` for ``H`` the stabilizer of a finite set
        of classes of ``A_L``, ``orbit_points`` and ``orbit_words`` its orbit and
        the transversal ``p |-> t_p`` of each point
        (:meth:`_discriminant_point_orbit_and_section`), and the family presenting
        it is the Schreier family ``t_(s.p)^-1 s t_p`` of that orbit.

        The order is the family's: orbit position outer, the free cover's letters
        inner.  Each member evaluates one action -- ``s.p``, which the section
        word is then read at -- so a consumer that selects a subfamily pays only
        for the members it reaches.  Trivial members, the pairs whose word first
        reaches their point, are yielded too: the selection skips them by their
        image.
        """
        free = augmentation.domain()
        letter_words = tuple(free.group_generators())
        letters = tuple(augmentation(letter) for letter in letter_words)
        action = self._discriminant_class_action()
        word_of = dict(zip(orbit_points, orbit_words))
        for position, current in enumerate(orbit_points):
            for letter_word, letter in zip(letter_words, letters):
                moved = action(letter, current)
                yield augmentation(
                    (~word_of[moved]) * letter_word * orbit_words[position]
                )

    def _discriminant_point_stabilizer_morphism(self, preimage, point):
        r"""The Schreier generating morphism of ``rho_L^{-1}(H)`` as the stabilizer of ``point``.

        ``preimage`` is ``rho_L^{-1}(H)``, ``point`` a finite set of classes of
        ``A_L`` whose stabilizer in ``O(A_L)`` is ``H``.  The action of ``O(L)``
        on the orbit of ``point`` is evaluated in the ``F_2`` model
        (:meth:`_discriminant_class_action`), so the coset space
        ``O(L)/rho_L^{-1}(H)`` is searched without the owned discriminant-form
        arithmetic a coset of ``H`` in ``O(A_L)`` would need; the descent from
        the transversal to the generators is the group layer's Schreier
        construction (``FiniteGSets.pointed_orbit``), not a second one here.
        """
        from sage_extensions.categories.group.g_sets import FiniteGSets

        coset_space = FiniteGSets(self).pointed_orbit(
            preimage, point, self._discriminant_class_action()
        )
        return coset_space.schreier_generating_morphism(drop_trivial=True)

    def discriminant_representation(self):
        r"""Return ``rho_A: O(L) -> O(A_L)``."""
        return self.lattice().discriminant_representation()

    def component_character(self):
        r"""Return the positive-cone component character when defined."""
        return self.lattice().component_character()

    def preimage(self, morphism, subgroup):
        r"""Return the subgroup ``morphism^{-1}(subgroup)`` of this group."""
        if morphism.domain() is not self:
            raise ValueError(
                f"cannot take the preimage of {subgroup} in {self} under {morphism}: its domain is {morphism.domain()}, not {self}"
            )
        return morphism.preimage_subgroup(
            subgroup,
            stated_clause=lambda: (
                f"{morphism}(g) lies in {_named_by_its_own_words(subgroup)}"
            ),
        )

    def kernel(self, morphism):
        r"""Return the kernel subgroup of a represented group morphism."""
        if morphism.domain() is not self:
            raise ValueError(
                f"the kernel of {morphism} is not a subgroup of {self}: its domain is {morphism.domain()}, not {self}"
            )
        return morphism.kernel()

    def stable_subgroup(self):
        r"""Return ``ker(O(L) -> O(A_L))``."""
        return self.lattice().stable_orthogonal_group()

    def component_subgroup(self):
        r"""Return the positive-cone-preserving subgroup when defined."""
        return self.lattice().positive_cone_subgroup()

    def _centralizer_construction(self, isometry):
        r"""Realization of the groups' centralizer hook: ``Z_{O(L)}(isometry)`` with its generators selected.

        Implementer side of ``OwnedGroups.ParentMethods._centralizer_construction``
        (``OWN-05``), called only by ``centralizer``.  The subgroup is the
        predicate subgroup ``{g : g f = f g}``; its group generators are
        computed on first request, by gluing the centralizers on the
        cyclotomic summands of ``isometry``
        (``lattice_centralizers.arithmetic_centralizer``).
        """
        from sage_extensions.categories.lattice_centralizers import (
            arithmetic_centralizer,
        )

        lattice = self.lattice()
        framing = tuple(lattice.module_generators())
        if all(isometry(generator) == generator for generator in framing) or all(
            isometry(generator) == -generator for generator in framing
        ):
            return self

        return arithmetic_centralizer(self, isometry)

    def _normalizer_construction(self, subgroup):
        r"""Realization of the groups' normalizer hook for a finite subgroup of ``O(L)``, ``L`` indefinite.

        Implementer side of ``OwnedGroups.ParentMethods._normalizer_construction``
        (``OWN-05``).  Reduction modulo 3 is injective on finite subgroups of
        ``GL_n(ZZ)`` (Minkowski), so a subgroup whose closure exceeds
        ``|GL_n(F_3)|`` elements is infinite and selects the general route.
        The generators of ``N(H)`` come from the twisted transporters of
        ``sage-indefinite-port``.
        """
        lattice = self.lattice()
        if (
            lattice.is_definite()
            or subgroup is self
            or not subgroup.has_selected_finite_group_generating_set()
        ):
            return None
        from sage.groups.matrix_gps.linear import GL
        from sage.rings.finite_rings.finite_field_constructor import GF
        from sage_indefinite_port.indefinite.finite_normalizers import (
            FiniteSubgroupNormalizer,
        )

        generators = tuple(subgroup.group_generators())
        framing = tuple(lattice.module_generators())
        bound = int(GL(len(framing), GF(3)).order())
        key = lambda g: tuple(str(g(x)) for x in framing)
        elements = {key(self.one()): self.one()}
        frontier = [self.one()]
        while frontier:
            current = frontier.pop()
            for generator in generators:
                following = current * generator
                if key(following) not in elements:
                    elements[key(following)] = following
                    frontier.append(following)
            if len(elements) > bound:
                return None

        def normalizes(automorphism):
            inverse = automorphism.inverse()
            return all(
                key(automorphism * generator * inverse) in elements
                for generator in generators
            )

        normalizer = StabilizerSubgroups(self)(
            subgroup,
            self.subgroup_conjugation_g_set().action_functor(),
            normalizes,
            lambda: f"normalizer of {_named_by_its_own_words(subgroup)} in {self}",
        )
        return normalizer.select_group_generators(
            lambda: finite_ordered_set(
                FiniteSubgroupNormalizer(lattice, generators).normalizer_generators()
            )
        )

    def intersection(self, *subgroups):
        r"""Return the intersection of represented subgroups of this orthogonal group."""
        return IntersectionSubgroups(self)(subgroups)

    def lattice(self):
        r"""Return \(L\), the lattice this orthogonal group acts on."""
        assert self.domain() is self.codomain(), (
            f"the isometries {self.domain()} -> {self.codomain()} are not an orthogonal group O(L): domain and codomain are different lattices"
        )
        return self.domain()

    @cached_method
    def natural_module_action_functor(self):
        r"""The action functor `BO(L) -> Mod_R` on the module of L."""
        from sage_extensions.categories.functors.group_actions import GroupActionFunctor
        from sage_extensions.categories.modules.pure.modules import Modules

        lattice = self.lattice()
        modules = Modules(lattice.base_ring())
        return GroupActionFunctor(
            self,
            modules,
            lattice,
            lambda automorphism: modules.Mor(lattice, lattice)(automorphism),
        )

    def stabilizer(self, target, action="setwise"):
        r"""Return a vector, sublattice, flag or family stabilizer in ``O(L)``.

        A lattice vector is fixed pointwise.  A represented lattice subobject
        accepts ``action='setwise'`` or ``action='pointwise'`` and delegates to
        the existing inclusion-based subgroup constructions.  A finite family
        ``v: I -> L`` (an element of ``Sets().Mor(I, L)``), or a coloured family
        ``i |-> (v_i, c_i)`` in ``Sets().Mor(I, L x C)``, has the stabilizer
        ``O(L)_[v] = {g : g o v = v o sigma for some colour-preserving bijection sigma of I}``,
        the image in ``O(L)`` of its stabilizer under ``O(L) x Sym_C(I)``; the
        kernel of that projection, ``K_v``, is trivial exactly when the coloured
        family is injective (``coloured_vector_families``).
        """
        lattice = self.lattice()
        from sage_extensions.categories.modules.pure.modules import (
            ModuleSubobjects,
        )
        from sage_extensions.categories.isotropic_orbits import (
            IsotropicFlag,
            _marked_isotropic_category,
            _marked_isotropic_object,
        )

        if isinstance(target, IsotropicFlag):
            if target.lattice() is not lattice:
                raise ValueError(
                    f"{target} is a flag in {target.lattice()}, not in {lattice}"
                )
            if action == "pointwise":
                return self.pointwise_stabilizer(target.top().inclusion())
            if action == "setwise":
                category = _marked_isotropic_category(
                    lattice, int(target.flag_length())
                )
                return category.apex_stabilizer(
                    _marked_isotropic_object(target, flag=True)
                )
            raise ValueError(
                f"action={action!r} must be 'setwise' or 'pointwise' for the flag {target}"
            )
        if target in ModuleSubobjects(lattice.base_ring()):
            embedding = target.inclusion()
            if embedding.codomain() is not lattice:
                raise ValueError(
                    f"{target} has no stabilizer in O({lattice}): it is a sublattice of {embedding.codomain()}, not of {lattice}"
                )
            if action == "setwise":
                return self.setwise_stabilizer(embedding)
            if action == "pointwise":
                return self.pointwise_stabilizer(embedding)
            raise ValueError(
                f"action={action!r} is not a stabilizer of the sublattice {target}: use 'setwise' (g(I) = I) or 'pointwise' (g fixes I elementwise)"
            )
        if action != "setwise":
            raise ValueError(
                f"action={action!r} applies only to sublattices; {target} is not a sublattice of {lattice}, and a vector or a family is stabilized up to reindexing"
            )
        if element_parent(target) is not lattice:
            return self._family_stabilizer(target)
        stabilizer = StabilizerSubgroups(self)(
            target,
            self.natural_module_action_functor(),
            lambda automorphism: automorphism(target) == target,
            lambda: f"g fixes {_named_by_its_own_words(target)}",
        )
        return stabilizer.select_group_generators(
            lambda: self.vector_stabilizer_generators(target)
        )

    @_instance_address_registry
    def _family_stabilizer(self, family):
        r"""``O(L)_[v]`` for a finite (coloured) family of vectors, with its computed group generators.

        The subgroup is cut out of ``O(L)`` by its definition: ``g`` carries
        the coloured family to itself up to a colour-preserving bijection of
        its indices.  Its generators are the stabilizer of the integral
        structure ``L`` under the rational configuration group of the family
        (``coloured_vector_families``), selected as its generating set; they
        are the computation's answer, untrusted like every answer.
        """
        from sage_extensions.categories.coloured_vector_families import (
            _matching,
            _realization,
            _stabilizer_generators,
        )

        realization = _realization(self.lattice(), family)

        def preserves_family(automorphism):
            return _matching(realization, realization, automorphism) is not None

        def cardinality():
            if realization.spans_lattice():
                return realization.stabilizer_cardinality()
            return realization.integral_stabilizer_cardinality()

        stabilizer = self.predicate_subgroup(
            preserves_family,
            lambda: (
                "isometries preserving the defining coloured vector family up to reindexing"
            ),
            character_data={"stabilized_family": family},
            cardinality_decision=cardinality,
            enumeration=lambda: (
                tuple(
                    self(images)
                    for images in realization.integral_configuration_element_images()
                )
                if realization.spans_lattice()
                else None
            ),
        )
        return stabilizer.select_group_generators(
            lambda: finite_ordered_set(_stabilizer_generators(self, family))
        )

    def index_action(self, family):
        r"""The action of ``O(L)_[v]`` on the index set ``I`` of an injective coloured family.

        For an injective coloured family ``(v_i, c_i)_{i in I}`` an element
        ``g`` of its stabilizer determines the colour-preserving bijection
        ``sigma = (v, c)^-1 o (g x id) o (v, c)`` of ``I``, and
        ``g . i = sigma(i)`` is an action.  The result is that finite
        ``O(L)_[v]``-set on ``I``; its ``permutation_representation()`` is the
        group morphism ``O(L)_[v] -> Sym(I)``.  For a family carrying one
        coloured vector at two indices ``sigma`` is determined only up to
        ``K_v`` and no action on ``I`` is defined.
        """
        from sage_extensions.categories.coloured_vector_families import (
            _assert_injective,
            _index_permutation,
        )
        from sage_extensions.categories.group.g_sets import FiniteGSets

        realization = _assert_injective(self, family)
        lattice = self.lattice()
        faithful = (
            lattice.is_nondegenerate() is True
            and realization.pairing_graph().rank() == lattice.rank()
        )
        return FiniteGSets(self.stabilizer(family))(
            realization.indices(),
            lambda automorphism, index: _index_permutation(self, family, automorphism)[
                index
            ],
            injectivity_decision=True if faithful else None,
        )

    def pointwise_stabilizer(self, embedding):
        r"""Return \(\{g\in O(L): g|_I=\mathrm{id}\}\) for \(\iota:I\hookrightarrow L\).

        A linear map that fixes a generating set of \(I\) fixes \(I\)
        pointwise, so the condition is decided on the framing of \(I\).

        The stabilizer retains the action owner's own vector decision as its
        ``vector_witness`` when the image of \(\iota\) is a primitive totally
        isotropic sublattice: that decision is
        :meth:`sage_extensions.categories.isotropic_parabolics.PrimitiveIsotropicSubobjects.ParentMethods.pointwise_vector_equivalence_witness`,
        and it identifies this stabilizer with the pointwise kernel of the
        parabolic at that subobject, which needs \(I=I^\perp\).  Otherwise no
        witness is retained, and the stabilizer's vector-equivalence call is then
        decided by whichever route its supergroup supplies; with none, that call
        refuses rather than answering from the ambient group, whose orbit is a
        different relation.
        """
        lattice = self.lattice()
        assert embedding.codomain() is lattice, (
            f"{embedding} does not embed into {lattice}, so its image has no stabilizer in O({lattice}); its codomain is {embedding.codomain()}"
        )
        source = embedding.domain()
        embedded = tuple(
            embedding(generator) for generator in source.module_generators()
        )
        isotropic = _primitive_isotropic_subobject_or_none(lattice, embedded)
        stabilizer = StabilizerSubgroups(self)(
            embedding,
            self.natural_module_action_functor(),
            lambda automorphism: all(
                automorphism(vector) == vector for vector in embedded
            ),
            lambda: f"g fixes {_named_by_its_own_words(embedding)} pointwise",
            vector_witness=(
                None
                if isotropic is None
                else isotropic.pointwise_vector_equivalence_witness
            ),
        )
        category = CosliceCategory(lattice.lattice_category(), source)
        marked = category.object(embedding)
        stabilizer.select_group_generators(
            lambda: self._marking_stabilizer_generators(category, marked, stabilizer)
        )
        return stabilizer

    def setwise_stabilizer(self, embedding):
        r"""Return \(\{g\in O(L): g(I)=I\}\) for \(\iota:I\hookrightarrow L\).

        The image of \(I\) is carried into itself by \(g\) exactly when every
        \(g(\iota(e))\) has a preimage under \(\iota\); asking the same of
        \(g^{-1}\) turns that containment into equality.  Both conditions are
        decided by the coordinate lift along \(\iota\), so the subgroup is
        constructed for indefinite \(L\) too.

        For a totally isotropic \(I\) this is the parabolic subgroup
        \(P_I\), whose Levi action on \(I^\perp/I\) and unipotent radical are
        read off the isotropic reduction of \(\iota\).

        When the image of \(\iota\) is a primitive totally isotropic sublattice
        the stabilizer retains that subobject's own vector decision,
        :meth:`sage_extensions.categories.isotropic_parabolics.PrimitiveIsotropicSubobjects.ParentMethods.vector_equivalence_witness`,
        which answers with a witness when the pointwise kernel supplies one and
        otherwise refuses, naming the image of the parabolic in \(O(I^\perp)\) as
        the undecided part.  Without such an image no witness is retained, and
        the stabilizer's vector-equivalence call then refuses rather than
        answering from the ambient group, whose orbit is a different relation.
        """
        lattice = self.lattice()
        assert embedding.codomain() is lattice, (
            f"{embedding} does not embed into {lattice}, so its image has no stabilizer in O({lattice}); its codomain is {embedding.codomain()}"
        )
        source = embedding.domain()
        embedded = tuple(
            embedding(generator) for generator in source.module_generators()
        )

        def preserves_image(automorphism):
            inverse = automorphism.inverse()
            return all(
                embedding.is_in_image(automorphism(vector))
                and embedding.is_in_image(inverse(vector))
                for vector in embedded
            )

        isotropic = _primitive_isotropic_subobject_or_none(lattice, embedded)
        stabilizer = StabilizerSubgroups(self)(
            embedding,
            self.natural_module_action_functor(),
            preserves_image,
            lambda: (
                f"g(im({_named_by_its_own_words(embedding)}))=im({_named_by_its_own_words(embedding)})"
            ),
            vector_witness=(
                None if isotropic is None else isotropic.vector_equivalence_witness
            ),
        )
        from sage_extensions.categories.abstract_categories.products import (
            FiniteOrdinalCategory,
        )

        category = Cat().Mor(FiniteOrdinalCategory(2), lattice.lattice_category())
        marked = category.object(embedding)
        return stabilizer.select_group_generators(
            lambda: self._marking_stabilizer_generators(category, marked, stabilizer)
        )

    def _assert_definite_over_integers(self, operation: str) -> None:
        r"""State the hypothesis of the finite routes of ``O(L)``: ``L`` definite of finite rank over ``ZZ``.

        ``O(L)`` is finite for such ``L`` (``lean-categories``
        ``orthogonalGroup_finite``, ``LeanCategories/Lattices/Valued/Mass.lean:41``,
        with ``L(-1)`` for negative definite ``L``).  A definite lattice over
        ``QQ`` is a quadratic space ``V`` whose ``O(V)`` is not finite in rank
        at least 2 (``O(x^2+y^2)`` contains the rotation ``(3/5, 4/5)``); no
        exact computation of it is supplied here (``CAT-01``).
        """
        lattice = self.domain()
        assert (
            lattice.base_ring() is _owned_integers()
            and lattice.module_rank().is_finite()
            and lattice.is_definite()
        ), (
            f"cannot {operation} O({lattice}) as a finite group: that computation is supplied for a definite "
            f"lattice of finite rank over ZZ, and {lattice} is a lattice over {lattice.base_ring()} of rank "
            f"{lattice.module_rank()}"
        )

    def _supplies_engine(self) -> bool:
        r"""Whether :meth:`_engine_group` is exact here: rank one over ``ZZ`` or ``QQ``, or definite of finite rank over ``ZZ``."""
        lattice = self.domain()
        if lattice is not self.codomain():
            return False
        rank_one = (
            lattice.base_ring() in (_owned_integers(), _owned_rationals())
            and lattice.module_rank() == 1
            and lattice.is_definite()
        )
        definite = (
            lattice.base_ring() is _owned_integers()
            and lattice.module_rank().is_finite()
            and lattice.is_definite()
        )
        return rank_one or definite

    @cached_method
    def _engine_group(self):
        r"""Return Sage's private orthogonal-group engine when it is exact.

        The public group remains this Mor of live lattice isometries.  Sage's
        ``GroupOfIsometries`` retains the finite group ``O(L)`` computed by PARI
        of a definite lattice of finite rank over ``ZZ``
        (``orthogonalGroup_finite``); its matrices act on row vectors, hence
        are transposed when converted to this Mor's column-image convention.
        At rank zero the empty basis determines a unique automorphism. Represent
        this trivial group privately by the one-dimensional identity matrix;
        the engine crossing below identifies it with the unique isometry of
        the zero lattice, not with a rank-one lattice isometry.
        In integral or rational rank one, exact roots of the defining isometry equation
        supply the finite matrix group. In higher rational rank, clearing
        denominators presents only the integral span of the chosen basis,
        whose finite group is not ``O(V)``.
        """
        lattice = self.domain()
        if lattice is not self.codomain():
            raise ValueError(
                f"the isometries {lattice} -> {self.codomain()} are not an orthogonal group O(L): domain and codomain are different lattices"
            )
        if lattice.module_rank() == 0:
            return MatrixGroup((identity_matrix(SageZZ, 1),)).subgroup(())
        if (
            lattice.base_ring() in (_owned_integers(), _owned_rationals())
            and lattice.module_rank() == 1
            and lattice.is_definite()
        ):
            from sage.rings.polynomial.polynomial_ring_constructor import PolynomialRing

            ring = _engine_ring(lattice.base_ring())
            polynomials = PolynomialRing(ring, "u")
            u = polynomials.gen()
            coefficient = _engine_component_matrix(lattice.gram_tensor())[0, 0]
            solutions = (coefficient * u**2 - coefficient).roots(multiplicities=False)
            return MatrixGroup(
                tuple(
                    engine_matrix(ring, [[solution]])
                    for solution in solutions
                    if solution != ring.one()
                )
            )
        self._assert_definite_over_integers("compute")
        from sage.modules.free_quadratic_module_integer_symmetric import IntegralLattice

        gram = _engine_component_matrix(lattice.gram_tensor()).change_ring(SageZZ)
        signature = lattice.signature_pair()
        if (
            signature.first() == lattice.base_ring().zero()
            and signature.second() != lattice.base_ring().zero()
        ):
            gram = -gram
        gram.set_immutable()
        order, generators = _definite_automorphisms(gram)
        engine = IntegralLattice(gram).orthogonal_group(
            gens=list(generators), is_finite=True
        )
        engine.gap().SetSize(order)
        return engine

    def _from_engine(self, _engine_element):
        r"""Transport one backend row-action isometry to a live automorphism."""
        engine = self._engine_group()
        return self._from_subgroup_engine(engine(_engine_element))

    def _from_backend_row_action(self, row_action_matrix):
        r"""Cross a private row-action matrix into this live isometry Mor."""
        codomain = self.codomain()
        ring = codomain.base_ring()
        generators = tuple(codomain.module_generators())
        return self(
            tuple(
                sum(
                    (
                        codomain.scalar_multiple(
                            _owned_engine_element(
                                ring, _engine_ring(ring)(coefficient)
                            ),
                            generator,
                        )
                        for coefficient, generator in zip(
                            column, generators, strict=True
                        )
                        if coefficient
                    ),
                    codomain.zero(),
                )
                for column in _engine_column_matrix_from_row_action(
                    row_action_matrix
                ).columns()
            )
        )

    def _row_action_matrix(self, automorphism):
        r"""Return the private row-action matrix of one live lattice isometry."""
        if element_parent(automorphism) is not self:
            raise ValueError(
                f"{automorphism} has no matrix in {self}: it lies in {element_parent(automorphism)}"
            )
        return _engine_row_action_matrix(automorphism)

    def _engine_action_matrix(self, automorphism):
        r"""Encode an owned isometry in the selected private matrix group."""
        row_action = self._row_action_matrix(automorphism)
        if self.domain().module_rank() == 0:
            assert row_action.nrows() == row_action.ncols() == 0
            return identity_matrix(SageZZ, 1)
        return row_action

    def _to_engine(self, automorphism):
        r"""Transport one live automorphism to the full private engine."""
        return self._engine_group()(self._engine_action_matrix(automorphism))

    def _engine_subgroup_from_generators(self, generators):
        r"""Build only the matrix group generated by the selected isometries.

        This does not require a presentation of the full orthogonal group.
        In particular, explicit isometries returned by an indefinite-lattice
        computation can generate their represented subgroup even when Sage has
        no engine for all of ``O(L)``.
        """
        matrices = tuple(
            self._engine_action_matrix(generator) for generator in generators
        )
        lattice = self.domain()
        if lattice.module_rank() == 0:
            return self._engine_group().subgroup(())
        if lattice.base_ring() is _owned_integers() and lattice.is_definite():
            from sage_extensions.categories.group.groups import (
                _engine_generated_subgroup,
            )

            ambient = self._engine_group()
            return _engine_generated_subgroup(
                ambient, tuple(ambient(matrix) for matrix in matrices)
            )
        if not matrices:
            rank = int(self.domain().module_rank())
            identity = engine_matrix.identity(SageZZ, rank)
            ambient = MatrixGroup((identity,))
            return ambient.subgroup(())
        return MatrixGroup(matrices)

    def _to_subgroup_engine(self, automorphism, engine_subgroup):
        r"""Cross a live isometry directly into a generated matrix subgroup."""
        return engine_subgroup(self._engine_action_matrix(automorphism))

    def _engine_subgroup_contains(self, automorphism, engine_subgroup):
        matrix = self._engine_action_matrix(automorphism)
        if any(
            matrix == generator.matrix() or matrix == generator.matrix().inverse()
            for generator in engine_subgroup.gens()
        ):
            return True
        return matrix in engine_subgroup

    def _from_subgroup_engine(self, engine_element):
        r"""Raise an element of a generated matrix subgroup to a live isometry."""
        row_action = engine_element.matrix()
        if self.domain().module_rank() == 0:
            assert row_action == identity_matrix(SageZZ, 1), (
                "the private group of the zero lattice contains only the identity"
            )
            return self.identity()
        return self._from_backend_row_action(row_action)

    @cached_method
    def _computed_group_generators(self):
        r"""Return generators of ``O(L)``, computed by a backend, as a finite ordered set of ``O(L)``.

        Protected realization hook (``OWN-05``): owner ``LatticeIsometryMor``;
        caller ``Lattices._core_automorphism_generators`` (read by ``CoreMor._initialize_vertex_group``)
        (the lattice implementer of ``CoreMor``'s core contract).

        For definite ``L`` over ``ZZ``, Sage's ``GroupOfIsometries`` computes the
        generators of the finite group ``O(L)``. Rational rank one uses the
        exact isometry-equation roots in the same engine boundary; other
        definite base-ring regimes reach the stated frontier. For a split nondegenerate binary
        lattice, the complete finite group is read from its two finite square
        fibres. For an indefinite ``L`` whose edgewalk completes a fundamental
        chamber, the wall reflections and chamber symmetries generate ``O(L)``
        (Vinberg's normalizer theorem; Belolipetsky, arXiv:1506.03111v4,
        Lemma 2.3, printed p. 7). Every other indefinite ``L`` keeps
        ``sage_indefinite_port``'s computation, whose generating claim remains
        untrusted engine output. In every case each computed isometry is
        constructed through ``O(L)`` into an element of ``O(L)``, and the
        family becomes one finite ordered set of ``O(L)``.
        """
        lattice = self.domain()
        if lattice.module_rank() == 0:
            generators = ()
        elif (
            lattice.base_ring() is _owned_integers()
            and lattice.module_rank() == 2
            and (discriminant := lattice_engines._binary_form_discriminant(lattice))
            != 0
            and discriminant > 0
            and discriminant.is_square()
        ):
            generators = tuple(
                self(images)
                for images in lattice_engines._split_binary_orthogonal_group_generators(
                    lattice
                )
            )
        elif lattice.is_definite():
            generators = tuple(
                self._from_engine(generator)
                for generator in self._engine_group().gens()
            )
        else:
            assert lattice.base_ring() is _owned_integers(), (
                f"the indefinite orthogonal-group algorithm computes O(L) for "
                f"integral lattices over ZZ, but {lattice} is over "
                f"{lattice.base_ring()}"
            )
            chamber = lattice_engines._edgewalk_orthogonal_group_generators(lattice)
            if chamber is not None:
                generators = tuple(self(generator) for generator in chamber)
            else:
                from sage_extensions.categories.lattices import Lattices
                from sage_indefinite_port.indefinite.marked_lattices import (
                    automorphism_group_generators,
                )

                category = Lattices(lattice.base_ring())
                with lattice_engines._pinned_source_randomness(lattice):
                    computed = tuple(automorphism_group_generators(category, lattice))
                generators = tuple(self(generator) for generator in computed)
        positions = Sets.Δ[len(generators) - 1]
        return FiniteOrderedSets().from_indexed(
            positions,
            lambda position: generators[int(position)],
            description=lambda: f"Orthogonal-group generators of {lattice}",
        )

    def structure_description(self):
        r"""Return GAP's descriptive structure label for a finite ``O(L)``.

        The maintained Sage ``GroupOfIsometries`` computation uses GAP internally and
        supplies ``StructureDescription``.  This method is intentionally
        descriptive only: GAP does not promise that the returned string is an
        isomorphism invariant, so no equality or subgroup decision in the
        owned layer depends on it.
        """
        self._assert_definite_over_integers("describe the structure of")
        return str(self._engine_group().structure_description())

    def __iter__(self):
        r"""Enumerate the elements of ``O(L)`` for the supported integral cases.

        A definite lattice has finite ``O(L)`` and uses Sage's exact finite
        group.  For higher-real-index integral lattices of rational Witt index
        zero or one, the indefinite port supplies a fair exhaustive
        enumeration by integral coordinate height. Every returned isometry is
        an element of *this* owned orthogonal group, and each element occurs
        after finitely many predecessors. It is an infinite, lazy enumeration,
        **not** a finite generating family or an emptiness decision.

        The low-Witt arithmetic group-generator algorithm remains a separate
        obligation; access to its elements does not pretend to solve it.
        """
        lattice = self.lattice()
        if (
            lattice.base_ring() is _owned_integers()
            and lattice.module_rank().is_finite()
            and lattice.is_nondegenerate()
            and not lattice.is_definite()
            and min(
                int(lattice.signature_pair().first()),
                int(lattice.signature_pair().second()),
            )
            >= 2
            and int(lattice.witt_index()) < 2
        ):
            from sage_indefinite_port.indefinite.low_witt import (
                fair_orthogonal_group_elements,
            )

            return (
                self(isometry) for isometry in fair_orthogonal_group_elements(lattice)
            )
        self._assert_definite_over_integers("enumerate")
        return (self._from_engine(element) for element in self._engine_group())

    def vector_equivalence_witness(self, left, right):
        r"""Return ``g in O(L)`` with ``g(left)=right``, or ``None``.

        For a definite lattice over ``ZZ`` this is an exact search through the
        finite group ``O(L)``; a definite lattice over another base ring reaches
        the stated frontier.  Indefinite vector equivalence belongs to its
        separate exact computation and is not approximated here.
        """
        lattice = self.domain()
        if lattice is not self.codomain():
            raise ValueError(
                f"{left} and {right} cannot be compared under the isometries {lattice} -> {self.codomain()}: these form no orthogonal group O(L)"
            )
        left = left if element_parent(left) is lattice else lattice(left)
        right = right if element_parent(right) is lattice else lattice(right)
        if left == right:
            return self.one()
        if lattice.q(left) != lattice.q(right):
            return None
        if not lattice.is_definite():
            from sage_indefinite_port.indefinite.marked_lattices import (
                isometry,
            )

            category, marked_left = _pointed_marking(lattice, left)
            source = category.base_object()
            marked_right = category.object(source.Mor(lattice)(lambda _label: right))
            return isometry(category, marked_left, marked_right)
        self._assert_definite_over_integers("search")
        for automorphism in self:
            if automorphism(left) == right:
                return automorphism
        return None

    def vector_orbit_set(self, square, subgroup=None):
        r"""Return the orbit set of ``subgroup`` (default ``O(L)``) on primitive vectors of ``square``.

        The set may be infinite. It iterates one vector per orbit by height, with exact
        equivalence and transporters, and makes no finiteness claim. The orbit set is
        the port's :class:`sage_indefinite_port.indefinite.pairing_slices.SubgroupVectorOrbits`.
        """
        from sage_indefinite_port.indefinite.pairing_slices import SubgroupVectorOrbits

        return SubgroupVectorOrbits(
            self.domain(), self if subgroup is None else subgroup, square
        )

    def vectors_are_equivalent(self, left, right) -> bool:
        r"""Return whether two vectors lie in the same ``O(L)``-orbit."""
        return self.vector_equivalence_witness(left, right) is not None

    def vector_stabilizer_generators(self, element):
        r"""Return generators of ``Stab_{O(L)}(element)``.

        ``Stab_{O(L)}(v)`` is the apex image of ``Aut`` of the pointed
        lattice ``(L, <q(v)> -> L)``, so this is the pointed case of the
        stabilizer of a marking (:meth:`_marking_stabilizer_generators`).

        The apex stabilizer is read from the category only where it is the
        answer: for definite ``L`` over ``ZZ`` it is a subgroup of the finite
        ``O(L)`` and :meth:`_marking_stabilizer_generators` reduces it.  For
        indefinite ``L`` the apex stabilizer is discarded and the generators are
        the marked-diagram decision's: the lattice category constructs them
        itself for a primitive isotropic vector
        (:meth:`...Lattices._pointed_vector_stabilizer_generators`) and for a
        primitive isotropic line or plane, and hands every other marking -- a
        non-isotropic vector, a sublattice of higher rank, another base ring --
        to ``sage-indefinite-port``.
        """
        lattice = self.domain()
        element = element if element_parent(element) is lattice else lattice(element)
        category, marked = _pointed_marking(lattice, element)
        stabilizer = category.apex_stabilizer(marked) if lattice.is_definite() else None
        return self._marking_stabilizer_generators(category, marked, stabilizer)

    def _finite_subgroup_generators(self, subgroup):
        r"""Generators of a subgroup of the finite ``O(L)`` of a definite lattice over ``ZZ``.

        The subgroup is listed in one pass over ``O(L)`` and reduced to a
        generating set in Sage's private finite isometry group; only live
        lattice isometries cross back into the public result.
        """
        self._assert_definite_over_integers("reduce a subgroup of")
        elements = tuple(
            automorphism for automorphism in self if automorphism in subgroup
        )
        engine_subgroup = self._engine_group().subgroup(
            tuple(self._to_engine(automorphism) for automorphism in elements)
        )
        return finite_ordered_set(
            tuple(
                self._from_engine(engine_isometry)
                for engine_isometry in engine_subgroup.gens()
            )
        )

    def _marking_stabilizer_generators(self, category, marked, stabilizer):
        r"""Generators of ``stabilizer``, the apex image in ``O(L)`` of ``Aut`` of a marked lattice with apex ``L``.

        ``stabilizer`` is ``category.apex_stabilizer(marked)``.  For definite
        ``L`` over ``ZZ`` it is a subgroup of the finite ``O(L)``, reduced to
        generators here.  For indefinite ``L`` the generators are the apex
        isometries that the lattice category's marked-diagram decision
        supplies (``sage-indefinite-port``); they are untrusted engine
        output.
        """
        lattice = self.lattice()
        if lattice.is_definite():
            return self._finite_subgroup_generators(stabilizer)
        import os as _os
        import time as _time

        if _os.environ.get("SE_DEBUG_STAGES"):
            print(
                f"[se-stage] _marked_automorphism_generators start t={_time.monotonic():.1f}",
                flush=True,
            )
        _t = _time.monotonic()
        result = lattice.lattice_category()._marked_automorphism_generators(
            category, marked
        )
        counted = list(result)
        if _os.environ.get("SE_DEBUG_STAGES"):
            print(
                f"[se-stage] _marked_automorphism_generators done in {_time.monotonic() - _t:.1f}s: {len(counted)} gens",
                flush=True,
            )
        return finite_ordered_set(tuple(counted))

    def _marking_category(self, marked):
        r"""The category of marked lattices with apex ``L`` of which ``marked`` is an object.

        The marking categories over ``Lattices(R)`` are ``Ar(Lattices)``,
        ``Fun([n], Lattices)``, the oriented isotropic flags and the coslices
        ``X/Lattices``; a coslice object names its ``X`` as the source of its
        arrow, and an oriented flag diagram its number of terms.
        """
        from sage_extensions.categories.abstract_categories.cat import _FunctorObject
        from sage_extensions.categories.abstract_categories.products import (
            FiniteOrdinalCategory,
        )
        from sage_extensions.categories.lattices import (
            OrientedFlagDiagram,
            OrientedIsotropicFlags,
        )

        lattice = self.lattice()
        lattices = lattice.lattice_category()
        sublattices = Cat().Mor(FiniteOrdinalCategory(2), lattices)
        flags = Cat().Mor(FiniteOrdinalCategory(3), lattices)
        diagram = marked.functor() if isinstance(marked, _FunctorObject) else marked
        match diagram:
            case OrientedFlagDiagram():
                category = OrientedIsotropicFlags(
                    lattices, int(diagram.oriented_flag().flag().flag_length())
                )
            case _ if marked in sublattices:
                category = sublattices
            case _ if marked in flags:
                category = flags
            case Functor() if (
                isinstance(marked.domain(), FiniteOrdinalCategory)
                and marked.codomain() is lattices
            ):
                category = Cat().Mor(marked.domain(), lattices)
            case _:
                category = CosliceCategory(lattices, marked.arrow().domain())
        assert marked in category, (
            f"{marked} is not a marked lattice: it is an object of none of Ar({lattices}), "
            f"Fun([n], {lattices}) or a coslice X/{lattices}"
        )
        return category

    def split_orbit(self, marked, subgroup):
        r"""One marked lattice in each ``H``-orbit of the ``O(L)``-orbit of ``marked``.

        ``G = O(L)`` acts on the marked lattices with apex ``L`` (objects of
        ``X/Lattices``, ``Ar(Lattices)`` or ``Fun([2], Lattices)``) by
        postcomposing the marking, ``g . m``, with stabilizer
        ``G_m = category.apex_stabilizer(m)``.  The ``G``-orbit of ``m`` is
        ``G/G_m``, and for ``H = subgroup`` its ``H``-orbits are the double
        cosets ``H \ G / G_m``: ``g . m`` and ``g' . m`` are carried onto one
        another by an element of ``H`` exactly when ``g'`` lies in ``H g G_m``.

        ``H`` contains the kernel of a finite-image character map
        ``rho: G -> Q`` (``H.contains_character_kernel()``), so these double
        cosets are those of ``rho(H) \ rho(G) / rho(G_m)``, computed by the
        character quotient of ``H`` from generators of ``G_m``
        (``OrthogonalCharacterQuotient.splitting_isometries``).  For ``H = G``
        there is one double coset and ``m`` is its representative.

        The result is the finite set of the representatives ``g . m``.  The
        stabilizer in ``H`` of ``g . m`` is ``H cap g G_m g^{-1}``, which is
        ``subgroup.intersection(category.apex_stabilizer(g . m))``.
        """
        category = self._marking_category(marked)
        stabilizer = category.apex_stabilizer(marked)
        assert stabilizer.supergroup() is self, (
            f"the orbit of {marked} under {self} is not defined: its marking ends at a lattice other "
            f"than {self.lattice()}"
        )
        match subgroup:
            case _ if subgroup is self:
                return finite_ordered_set((marked,))
            case _ if (
                subgroup in PredicateSubgroups(self)
                and subgroup.supergroup() is self
                and subgroup.contains_character_kernel()
            ):
                from sage_extensions.categories.abstract_categories.products import (
                    FiniteOrdinalCategory,
                )

                quotient = subgroup.finite_character_quotient()
                lattice = self.lattice()
                arrows = Cat().Mor(FiniteOrdinalCategory(2), lattice.lattice_category())
                if category is arrows:
                    arrow = marked.arrow()
                    if arrow.domain().module_rank() == 1:
                        images = tuple(
                            arrow(point) for point in arrow.domain().module_generators()
                        )
                        if (
                            len(images) == 1
                            and images[0].is_primitive()
                            and images[0].q() == lattice.base_ring().zero()
                        ):
                            line_image = quotient.isotropic_line_stabilizer_image(
                                lattice.subobject_on(images)
                            )
                            if line_image == "NOSPLIT":
                                return finite_ordered_set((marked,))
                            if line_image is not None:
                                return finite_ordered_set(
                                    tuple(
                                        category.apex_action(splitting, marked)
                                        for splitting in quotient.splitting_isometries_from_line_class(
                                            *line_image
                                        )
                                    )
                                )
                stabilizer_generators = self._marking_stabilizer_generators(
                    category, marked, stabilizer
                )
                return finite_ordered_set(
                    tuple(
                        category.apex_action(splitting, marked)
                        for splitting in quotient.splitting_isometries(
                            stabilizer_generators
                        )
                    )
                )
        from sage_extensions.categories.group.predicate_subgroups import (
            PreimageSubgroups,
        )

        if (
            subgroup in PreimageSubgroups(self)
            and subgroup.supergroup() is self
            and subgroup.preimage_morphism().codomain().is_finite() is True
        ):
            representation = subgroup.preimage_morphism()
            image = representation.codomain()
            stabilizer_image = image.subgroup(
                tuple(
                    representation(generator)
                    for generator in self._marking_stabilizer_generators(
                        category, marked, stabilizer
                    )
                )
            )
            double_cosets = image.left_cosets(stabilizer_image).double_cosets(
                subgroup.target_subgroup()
            )
            representative = double_cosets.double_coset_section()
            section = representation.image_section()
            return finite_ordered_set(
                tuple(
                    category.apex_action(section(representative(orbit)), marked)
                    for orbit in double_cosets
                )
            )
        assert False, (
            f"cannot split the orbit of {marked} under {self} along {subgroup}: the splitting is "
            f"computed through a finite quotient of {self} by characters (discriminant, determinant, "
            f"spinor norm) or a finite-codomain preimage, and {subgroup} is neither"
        )

    @cached_method
    def congruence_representation(self, modulus):
        r"""Return ``O(L) ->> im`` in the automorphism group of ``L/mL``, onto the actual finite image.

        The modulus may be composite: the target acts on the finite module
        ``L/mL`` itself.
        """
        lattice = self.domain()
        ring = lattice.base_ring()
        residues = ring.quotient_ring(ring.ideal([ring(modulus)]))
        scalar_change = lattice.orthogonal_group_base_change(residues.quotient_map())
        changed = scalar_change.codomain().domain()
        general_linear = changed.general_linear_group()

        def reduce(isometry):
            reduced = scalar_change(isometry)
            return general_linear(
                {
                    label: reduced(changed.module_generator(label))
                    for label in changed.module_generating_set()
                }
            )

        representation = self.Mor(general_linear)(reduce).image_factorization()[0]
        assert representation.codomain().is_finite() is True, (
            f"the image of {self} in Aut(L/{modulus}L) is finite"
        )
        return representation

    def joint_arithmetic_representation(
        self,
        *,
        determinant=False,
        real_spinor=False,
        field_spinor=False,
        positive_cone=False,
        field_map=None,
        form_multiplier=None,
        level_modulus=None,
        ambient_generators=None,
    ):
        r"""The *actual* finite image of the joint orthogonal arithmetic characters.

        Return an owned group morphism ``G ->> F``, where ``G`` is this
        ``O(L)`` or the subgroup generated by ``ambient_generators``. The
        target is the genuine image of the simultaneous discriminant,
        determinant, normalized real spinor, selected field-spinor square
        class, positive-cone (signature (1,n) only) and level reduction
        maps. It is **not** the independent product of their target groups.

        Every subgroup of ``F`` therefore has its exact integral preimage,
        kernel, image section, relative index and complete Schreier
        generators through the existing owned-group operations. Finite
        marked orbit splitting and transporter consumers use this same
        morphism; they never work with raw residue matrices or a surrogate
        subgroup of the full symmetric group on the image keys.

        The indefinite arithmetic computation lives at the port owner;
        this method is the public orthogonal-group entry point and returns
        only a preamble group morphism.
        """
        from sage_indefinite_port.indefinite.recursive import EichlerRecursion

        return EichlerRecursion().joint_discriminant_character_representation(
            self.lattice(),
            determinant=determinant,
            real_spinor=real_spinor,
            field_spinor=field_spinor,
            positive_cone=positive_cone,
            field_map=field_map,
            form_multiplier=form_multiplier,
            level_modulus=level_modulus,
            ambient_generators=ambient_generators,
        )

    def congruence_preimage(self, modulus, target=None):
        r"""Return the preimage in ``O(L)`` of a subgroup of the actual image in ``Aut(L/mL)``.

        Without ``target`` this is the principal congruence subgroup
        ``Gamma(m)``, the kernel of the reduction.
        """
        representation = self.congruence_representation(modulus)
        selected = representation.codomain().subgroup(()) if target is None else target
        return representation.preimage_subgroup(
            selected,
            stated_clause=lambda: (
                f"{representation}(g) lies in {_named_by_its_own_words(selected)}"
            ),
        )

    def congruence_multilevel_stabilizer(self, levels):
        r"""The exact joint integral stabilizer of marked reductions at several levels.

        ``levels`` is a finite family of triples ``(m, vectors, sublattices)``:
        at level ``m``, each listed vector is fixed modulo ``mL`` and each
        listed sublattice's image in ``L/mL`` is preserved *setwise*.
        Ordered positions are labelled, so their stabilizers intersect;
        no permutation of the markings is silently allowed.

        Let ``M=lcm(m_i)`` and ``rho_M: O(L) ->> F`` be the actual image.
        Since ``m_i | M``, every element of ``ker(rho_M)`` acts trivially
        on ``L/m_i L``. Consequently the simultaneous marks form a finite
        ``F``-set, and their integral stabilizer is exactly the preimage of
        the point stabilizer in that *one* actual finite image. The
        generic finite-G-set and preimage/Schreier constructions provide
        exact generators, membership and integral lifts. There is no
        intersection of independently enumerated coset systems.

        Residue vectors are identified by their coordinates modulo ``m_i``.
        Residue submodules are represented by the *integral* sublattice
        ``S_i+m_i L`` in row Hermite normal form, including ``m_i I`` among
        the generators. This is canonical under a change of generators
        even for nonprimitive sublattices and composite moduli, where
        residue submodules need not be free over ``ZZ/m_i``. Rectangular
        HNFs' zero rows must be discarded: they are not part of the lattice
        and otherwise cause a false, nonterminating orbit of tuple keys.

        We act on each residue using any integral lift into ``L/M L``.
        The result modulo ``m_i`` is independent of that choice because
        every automorphism of ``L/M L`` preserves ``m_i(L/M L)``.
        """
        from math import lcm
        from sage.matrix.constructor import matrix
        from sage.rings.integer_ring import ZZ as SageZZ
        from sage_extensions.categories.group.g_sets import FiniteGSets
        from sage_extensions.categories.rings.ring_foundation import _engine_element

        lattice = self.lattice()
        prepared = []
        for modulus, vectors, sublattices in levels:
            modulus_integer = abs(int(modulus))
            if not modulus_integer or modulus_integer != abs(modulus):
                raise ValueError("each finite-level modulus must be a nonzero integer")
            vectors, sublattices = tuple(vectors), tuple(sublattices)
            for vector in vectors:
                if element_parent(vector) is not lattice:
                    raise ValueError(f"{vector} is not a vector of {lattice}")
            for sublattice in sublattices:
                if sublattice.codomain() is not lattice:
                    raise ValueError(f"{sublattice} is not an inclusion into {lattice}")
            if modulus_integer != 1 and (vectors or sublattices):
                prepared.append((modulus_integer, vectors, sublattices))
        if not prepared:
            return self

        common_modulus = lcm(*(entry[0] for entry in prepared))
        representation = self.congruence_representation(common_modulus)
        image = representation.codomain()
        residue_module = image.supergroup().domain()
        ambient_labels = tuple(lattice.module_generating_set())
        residue_labels = tuple(residue_module.module_generating_set())
        residue_ring = residue_module.base_ring()
        dimension = len(ambient_labels)

        def integer_rows(points):
            return tuple(
                tuple(int(point.to_vector()(label)) for label in ambient_labels)
                for point in points
            )

        def hnf(rows, modulus):
            lifts = [list(row) for row in rows]
            lifts.extend(
                [modulus if i == j else 0 for j in range(dimension)]
                for i in range(dimension)
            )
            hermite = matrix(SageZZ, lifts).hermite_form()
            return tuple(
                tuple(int(entry) for entry in row) for row in hermite.rows() if any(row)
            )

        state = tuple(
            (
                modulus,
                tuple(
                    tuple(entry % modulus for entry in row)
                    for row in integer_rows(vectors)
                ),
                tuple(
                    hnf(
                        integer_rows(
                            sublattice(point)
                            for point in sublattice.domain().module_generators()
                        ),
                        modulus,
                    )
                    for sublattice in sublattices
                ),
            )
            for modulus, vectors, sublattices in prepared
        )

        def lift_row(row):
            return residue_module.linear_combination(
                {
                    label: residue_ring(value)
                    for label, value in zip(residue_labels, row, strict=True)
                    if value
                }
            )

        def reduced_row(isometry, row, modulus):
            coordinates = isometry(lift_row(row)).to_vector()
            return tuple(
                int(_engine_element(residue_ring, coordinates(label))) % modulus
                for label in residue_labels
            )

        def action(isometry, marking):
            return tuple(
                (
                    modulus,
                    tuple(reduced_row(isometry, row, modulus) for row in vector_rows),
                    tuple(
                        hnf(
                            (reduced_row(isometry, row, modulus) for row in submodule),
                            modulus,
                        )
                        for submodule in submodule_keys
                    ),
                )
                for modulus, vector_rows, submodule_keys in marking
            )

        finite_action = FiniteGSets(image).from_finite_orbits((state,), action)
        stabilizer = finite_action.stabilizer(state)
        return representation.preimage_subgroup(
            stabilizer,
            stated_clause=lambda: (
                "g fixes the specified vectors and submodules at their selected levels"
            ),
        )

    def congruence_marking_stabilizer(self, modulus, *, vectors=(), sublattices=()):
        r"""Simultaneous vector and submodule congruence stabilizer at one level.

        Specialized from the single finite-image construction
        :meth:`congruence_multilevel_stabilizer`; unlike separately formed
        intersections, this retains one joint actual image, section and
        Schreier subgroup. Vectors are fixed individually and submodules
        setwise, irrespective of their generating bases.
        """
        return self.congruence_multilevel_stabilizer(((modulus, vectors, sublattices),))

    def congruence_vector_stabilizer(self, modulus, vector):
        r"""Exact integral stabilizer of ``vector mod mL`` through the actual finite image.

        The result fixes this residue pointwise, not merely the line it spans.
        See :meth:`congruence_marking_stabilizer` for the shared construction.
        """
        return self.congruence_marking_stabilizer(modulus, vectors=(vector,))

    def congruence_sublattice_stabilizer(self, modulus, sublattice):
        r"""Exact setwise stabilizer of ``(S+mL)/mL``, including composite ``m``.

        For ``mL <= S <= L`` this is exactly ``Stab_{O(L)}(S)``. It preserves
        the image submodule rather than fixing a chosen generating family;
        see :meth:`congruence_marking_stabilizer` for the shared construction.
        """
        return self.congruence_marking_stabilizer(modulus, sublattices=(sublattice,))

    def nonprimitive_sublattice_classes(self, saturated, divisors):
        r"""Return one inclusion per ``Stab(S)``-class of ``J <= S`` with the given elementary divisors."""
        from sage_indefinite_port.indefinite.marked_lattices import (
            nonprimitive_sublattice_classes,
        )

        return finite_ordered_set(
            nonprimitive_sublattice_classes(
                saturated, tuple(int(divisor) for divisor in divisors)
            )
        )

    def isotropic_are_equivalent(self, left, right, *, flag=False):
        r"""Return whether one element of ``O(L)`` carries ``left`` to ``right``."""
        return self.isotropic_equivalence_witness(left, right, flag=flag) is not None

    def isotropic_orbit_iterator(self, rank, *, height_bound=None):
        r"""Yield the first primitive isotropic subobject of each ``O(L)``-orbit in Hermite-form order."""
        from sage_extensions.categories.isotropic_orbits import (
            _isotropic_orbit_iterator,
        )

        return _isotropic_orbit_iterator(self, self.domain(), rank, height_bound)

    def joint_eigensublattices(self, involutions):
        r"""Return the nonzero primitive sublattices ``L_chi`` of pairwise commuting involutions.

        The key of each is its sign tuple ``chi``. Eigenspaces of distinct
        characters are orthogonal, so their sum has finite index in ``L``.
        """
        from itertools import product

        from sage.matrix.constructor import matrix
        from sage.rings.integer_ring import ZZ as SageZZ

        lattice = self.lattice()
        involutions = tuple(involutions)
        points = tuple(lattice.module_generators())
        labels = tuple(lattice.module_generating_set())
        for involution in involutions:
            if any(involution(involution(point)) != point for point in points):
                raise ValueError(f"{involution} is not an involution")
        for left in involutions:
            for right in involutions:
                if any(left(right(point)) != right(left(point)) for point in points):
                    raise ValueError(
                        f"the involutions {left} and {right} do not commute"
                    )

        def row(point):
            return [int(point.to_vector()(label)) for label in labels]

        size = len(labels)
        result = {}
        for chi in product((1, -1), repeat=len(involutions)):
            system = matrix(SageZZ, 0, size)
            for sign, involution in zip(chi, involutions, strict=True):
                system = system.stack(
                    (
                        matrix(SageZZ, [row(involution(point)) for point in points])
                        - sign * matrix.identity(SageZZ, size)
                    ).transpose()
                )
            kernel = system.right_kernel().basis_matrix()
            if kernel.nrows() == 0:
                continue
            result[chi] = lattice.subobject_on(
                tuple(
                    lattice.linear_combination(
                        {
                            label: lattice.base_ring()(int(entry))
                            for label, entry in zip(labels, vector_, strict=True)
                            if entry
                        }
                    )
                    for vector_ in kernel.rows()
                )
            )
        return result

    def commuting_involutions_centralizer_generators(self, involutions):
        r"""Return generators of ``C_{O(L)}(f_1,...,f_s)`` for pairwise commuting involutions.

        A centralizing isometry preserves each ``L_chi``, and a tuple in
        the product of their orthogonal groups extends to ``L`` exactly when
        it preserves the glue ``L/M``, for ``M`` the sum of the ``L_chi``.
        """
        lattice = self.lattice()
        pieces = self.joint_eigensublattices(involutions)
        inclusions = tuple(piece.inclusion() for piece in pieces.values())
        adapted_points = tuple(
            inclusion(generator)
            for inclusion in inclusions
            for generator in inclusion.domain().module_generators()
        )
        sum_inclusion = lattice.subobject_on(adapted_points).inclusion()
        total = sum_inclusion.domain()
        ring = lattice.base_ring()
        adapted = ring.free_module(len(adapted_points))
        adapted_labels = tuple(adapted.module_generating_set())
        coordinates = adapted.Mor(total)(
            dict(
                zip(
                    adapted_labels,
                    (sum_inclusion.lift(point) for point in adapted_points),
                    strict=True,
                )
            )
        )

        def block(position, factor_generator):
            images = [
                inclusion(
                    factor_generator(generator) if index == position else generator
                )
                for index, inclusion in enumerate(inclusions)
                for generator in inclusion.domain().module_generators()
            ]

            def image(label):
                vector_ = coordinates.lift(total.module_generator(label)).to_vector()
                return sum(
                    (
                        total.scalar_multiple(vector_(name), sum_inclusion.lift(point))
                        for name, point in zip(adapted_labels, images, strict=True)
                    ),
                    total.zero(),
                )

            return total.O()(image)

        generators = tuple(
            block(position, generator)
            for position, inclusion in enumerate(inclusions)
            for generator in inclusion.domain().O().group_generators()
        )
        extension = total.Emb(lattice)(
            lambda label: sum_inclusion(total.module_generator(label))
        )
        return tuple(
            extension.extended_subgroup(
                total.O().subgroup(generators)
            ).group_generators()
        )

    def exact_primitive_isotropic_line_orbit_iterator(self):
        r"""Fair moving-line orbit stream, identifying primitive null vectors up to sign.

        This is an exact, potentially nonterminating iterator; it does not
        claim that a finite complete set of line orbits has been produced.
        """
        from sage_indefinite_port.indefinite.marked_lattices import (
            iter_primitive_isotropic_line_classes,
        )

        return iter_primitive_isotropic_line_classes(self.lattice())

    def exact_vector_orbit_iterator(self, square, *, primitive_only=False):
        r"""Fair fixed-square orbit stream with exact pointed-isometry deduplication.

        The iterator makes no finite-class or termination claim.  Every
        returned value is an actual lattice vector; comparisons use the
        port's exact pointed-isometry operation.
        """
        from sage_indefinite_port.indefinite.marked_lattices import RECURSION

        return RECURSION.exact_vector_orbit_iterator(
            self.lattice(), int(square), primitive_only=primitive_only
        )

    def exact_isometry_iterator(self):
        r"""Fairly enumerate actual integral isometries, without claiming finite generation.

        This is an exact, potentially nonterminating stream of O(L) elements.
        It is not a replacement for ``group_generators()``: even a long
        finite prefix gives no completeness certificate for an infinite
        arithmetic group.
        """
        from sage_indefinite_port.indefinite.recursive import (
            iter_exact_integral_orthogonal_isometries,
        )

        return iter_exact_integral_orthogonal_isometries(self.lattice())

    def vector_orbit_representatives(self, square, *, content=None):
        r"""Return one representative of each ``O(L)``-orbit of square ``square``.

        ``content`` selects the stratum ``c * (primitive of square n/c^2)``.
        Every isometry preserves content, so the strata do not interact.

        For a definite lattice over ``ZZ`` the represented shell is finite, and
        ``O(L)`` is finite, so this is an exact finite quotient with no search
        bound; a definite lattice over another base ring reaches the stated
        frontier.
        """
        lattice = self.domain()
        square = lattice.base_ring()(int(square))
        if (
            square == lattice.base_ring().zero()
            and not lattice.is_definite()
            and not lattice.is_nondegenerate()
        ):
            return _degenerate_null_orbits(lattice, content)
        if content is not None:
            selected = lattice.base_ring()(int(content))
            if selected <= lattice.base_ring().zero():
                raise ValueError(
                    f"the content of a nonzero vector is positive, but it is {content}"
                )
            if square % (selected * selected) != lattice.base_ring().zero():
                return finite_ordered_set(())
            primitive_square = square // (selected * selected)
            return finite_ordered_set(
                tuple(
                    lattice.scalar_multiple(selected, representative)
                    for representative in _primitive_pointed_classes(
                        lattice, primitive_square
                    )
                )
            )
        if not lattice.is_definite():
            if square == lattice.base_ring().zero():
                primitive = tuple(_primitive_pointed_classes(lattice, square))
                zero = lattice.zero()
                if not primitive:
                    return finite_ordered_set((zero,))
                orbit_count = len(primitive)

                def element_at(index):
                    position = int(index)
                    if position == 0:
                        return zero
                    content_position, orbit_position = divmod(position - 1, orbit_count)
                    return lattice.scalar_multiple(
                        lattice.base_ring()(content_position + 1),
                        primitive[orbit_position],
                    )

                def index_of(vector):
                    if element_parent(vector) is not lattice:
                        return None
                    if vector == zero:
                        return NN(0)
                    if vector.q() != square:
                        return None
                    content = int(vector.content())
                    primitive_part = vector.primitive_part()
                    orbit_position = next(
                        (
                            position
                            for position, representative in enumerate(primitive)
                            if primitive_part == representative
                        ),
                        None,
                    )
                    if orbit_position is None:
                        return None
                    return NN(1 + (content - 1) * orbit_count + orbit_position)

                return OrderedEnumeratedSets()(
                    NN,
                    element_at,
                    index_of=index_of,
                    description=lambda: (
                        f"Square-zero orbit representatives of {lattice}"
                    ),
                )
            representatives = []
            for content in abs(square).divisors():
                if square % (content * content) != lattice.base_ring().zero():
                    continue
                primitive_square = square // (content * content)
                representatives.extend(
                    lattice.scalar_multiple(content, representative)
                    for representative in _primitive_pointed_classes(
                        lattice, primitive_square
                    )
                )
            return finite_ordered_set(tuple(representatives))
        self._assert_definite_over_integers("split a square shell into the orbits of")
        remaining = {
            _framing_tuple(vector): vector
            for vector in lattice.vectors_of_square(square)
        }
        representatives = []
        while remaining:
            _coordinates, representative = next(iter(remaining.items()))
            representatives.append(representative)
            for automorphism in self:
                image = automorphism(representative)
                remaining.pop(_framing_tuple(image), None)
        return finite_ordered_set(representatives)

    def isotropic_orbit_representatives(self, rank, *, flag=False):
        r"""Return null-subobject orbits; with ``flag=True``, accept a ``FlagType`` or complete-flag rank."""
        return _isotropic_orbit_representatives(self, rank, flag=flag)

    def cusps(self, rank=1):
        r"""Return the ``O(L)``-orbits of primitive isotropic rank-``rank`` subobjects.

        The orbits are pairwise distinct -- ``isotropic_orbit_representatives``
        yields one representative an orbit -- so the row's points are admitted
        as they are produced rather than through a table of them: a cusp's hash
        is constant over its universe (``_CuspEngine.__hash__``: representatives
        are not canonical), so that table asks a transporter question for every
        pair of the row.
        """
        from sage_extensions.categories.isotropic_orbits import _cusp
        from sage_extensions.categories.sets.finite_ordered_sets import (
            _distinct_finite_ordered_set,
        )

        return _distinct_finite_ordered_set(
            _cusp(representative)
            for representative in self.isotropic_orbit_representatives(rank)
        )

    def tits_building_incidence(self):
        r"""Return the line/plane incidence in the full orthogonal-group quotient building."""
        from sage_extensions.categories.isotropic_orbits import CuspIncidence

        lattice = self.lattice()
        line_cusps = self.cusps(1)
        plane_cusps = self.cusps(2)
        incidences = []
        for flag in self.isotropic_orbit_representatives(2, flag=True):
            line, plane = flag.terms()
            line_vertices = tuple(cusp for cusp in line_cusps if line in cusp)
            plane_vertices = tuple(cusp for cusp in plane_cusps if plane in cusp)
            if len(line_vertices) != 1 or len(plane_vertices) != 1:
                raise ArithmeticError(
                    f"the isotropic flag {flag} of {lattice} has line {line} in "
                    f"{len(line_vertices)} O(L)-orbits of isotropic lines and plane {plane} in "
                    f"{len(plane_vertices)} O(L)-orbits of isotropic planes; each must lie in exactly one"
                )
            line_cusp = line_vertices[0]
            plane_cusp = plane_vertices[0]
            line_transporter = line_cusp.transporter_witness(line)
            plane_transporter = plane_cusp.transporter_witness(plane)
            if line_transporter is None or plane_transporter is None:
                raise ArithmeticError(
                    f"the isotropic flag {flag} of {lattice} lies in the cusps {line_cusp} and "
                    f"{plane_cusp}, but no element of O(L) carries their representatives "
                    f"to its line {line} and plane {plane}"
                )
            incidences.append(
                CuspIncidence(
                    flag,
                    line_cusp,
                    plane_cusp,
                    line_transporter,
                    plane_transporter,
                    self.isotropic_stabilizer_generators(flag, flag=True),
                )
            )
        assert all(incidence.lattice() is lattice for incidence in incidences), (
            f"an incidence of cusps of O({lattice}) belongs to a different lattice than {lattice}"
        )
        return finite_ordered_set(tuple(incidences))

    def orbit_decomposition(self, locus):
        r"""Return exact orbit data on a represented locus supported by this group.

        The first supported infinite locus is the primitive isotropic vector
        locus.  It uses the exact rank-one isotropic orbit computation and returns a
        structured finite list of orbits, each retaining its representative,
        stabilizer and transporter operation.  The locus states which orbit
        decomposition it has.
        """
        if locus is self.lattice().primitive_isotropic_vectors():
            return _primitive_isotropic_vector_orbit_decomposition(self, locus)
        return locus.orbit_decomposition(self)

    def isotropic_equivalence_witness(self, left, right, *, flag=False):

        return _isotropic_equivalence_witness(self, left, right, flag=flag)

    def oriented_isotropic_orbit_representatives(self, flag_type):
        r"""Return the classes of primitive isotropic flags of ``flag_type`` with oriented graded pieces."""
        from sage_extensions.categories.isotropic_orbits import (
            _oriented_isotropic_orbit_representatives,
        )

        return _oriented_isotropic_orbit_representatives(self, flag_type)

    def oriented_isotropic_equivalence_witness(self, left, right):
        r"""Return an isometry carrying one oriented isotropic flag to another, or ``None``."""
        from sage_extensions.categories.isotropic_orbits import (
            _oriented_isotropic_equivalence_witness,
        )

        return _oriented_isotropic_equivalence_witness(self, left, right)

    def oriented_isotropic_stabilizer_generators(self, oriented):
        r"""Return generators of the stabilizer of an oriented isotropic flag."""
        from sage_extensions.categories.isotropic_orbits import (
            _oriented_isotropic_stabilizer_generators,
        )

        return _oriented_isotropic_stabilizer_generators(self, oriented)

    def isotropic_stabilizer_generators(self, obj, *, flag=False, pointwise=False):
        r"""Integral isotropic stabilizer generators, setwise or pointwise on the top term."""
        if pointwise:
            if not flag:
                raise ValueError(
                    "pointwise=True requires an isotropic flag; use pointwise_stabilizer for a sublattice"
                )
            from sage_extensions.categories.isotropic_orbits import IsotropicFlag

            if not isinstance(obj, IsotropicFlag):
                raise ValueError(
                    "pointwise flag stabilizers require an IsotropicFlag object"
                )
            from sage_indefinite_port.indefinite.marked_lattices import INDUCTION

            return INDUCTION.flag_pointwise_automorphism_generators(obj)
        return _isotropic_stabilizer_generators(self, obj, flag=flag)

    def compose(self, second, first):
        r"""Return ``second ∘ first`` as an isometry."""
        if first.codomain() is not second.domain():
            raise ValueError(
                f"cannot compose {second} after {first}: the codomain {first.codomain()} of {first} is not the domain {second.domain()} of {second}"
            )
        domain, middle, codomain = first.domain(), first.codomain(), second.codomain()
        ring = domain.base_ring()
        if ring.is_commutative() is True and _linear_algebra_ring(ring) is not ring:
            modules = domain.module_category()
            matrices = MatrixSpaces(ring)
            if (
                modules.Mor(domain, middle) in matrices
                and modules.Mor(middle, codomain) in matrices
            ):
                product = _engine_matrix(second.module_morphism()) * _engine_matrix(
                    first.module_morphism()
                )
                linear = _morphism_from_engine_matrix(
                    modules.Mor(domain, codomain), product
                )
                parent = domain.Isom(codomain)
                return parent.element_class(parent, linear)
        return first.domain().Isom(second.codomain())(
            lambda label: second(first(first.domain().module_generator(label)))
        )

    def _emptiness_decision(self) -> bool | None:
        r"""``Isom(L, M) = ∅``, supplied to the ``Sets`` emptiness hook, decided without constructing an isometry where a theorem allows.

        :meth:`_isometry_decision` owns the decision; an isometry is built
        only by :meth:`an_element`.  An undecided case supplies no decision,
        and ``Sets.is_empty`` returns the proposition.
        """
        match self._isometry_decision()[0]:
            case True:
                return True
            case False:
                return False
            case _:
                return None

    def _isometry_from_column_matrix(self, transformation):
        r"""The isometry whose \(j\)-th generator image has the \(j\)-th column of ``transformation`` as coordinates."""
        domain = self.domain()
        codomain = self.codomain()
        domain_rank = int(domain.module_rank())
        codomain_rank = int(codomain.module_rank())
        if (
            transformation.nrows() != codomain_rank
            or transformation.ncols() != domain_rank
        ):
            raise ValueError(
                f"the matrix of an isometry {domain} -> {codomain} must have shape "
                f"({codomain_rank}, {domain_rank}), but {transformation} has shape "
                f"({transformation.nrows()}, {transformation.ncols()})"
            )
        if domain_rank != codomain_rank:
            raise ValueError(
                f"there is no matrix isometry {domain} -> {codomain}: the ranks "
                f"{domain_rank} and {codomain_rank} differ"
            )

        from sage_extensions.categories.modules.pure.modules import (
            _linear_arrow_from_engine_matrix,
        )
        from sage_extensions.categories.rings.ring_foundation import (
            _linear_algebra_ring,
        )

        def framed(mor, matrix):
            snapshot = matrix.change_ring(_linear_algebra_ring(mor.base_ring()))
            snapshot.set_immutable()
            return _linear_arrow_from_engine_matrix(mor, snapshot)

        forward = framed(domain.module_category().Mor(domain, codomain), transformation)
        inverse = framed(
            codomain.module_category().Mor(codomain, domain), transformation.inverse()
        )
        module_isomorphism = (
            domain.module_category()
            .Core()
            .Mor(domain, codomain)(
                forward,
                inverse,
            )
        )
        return self.element_class(self, module_isomorphism)

    @cached_method
    def _isometry_decision(self):
        r"""The decision whether this isometry Mor object is empty, and the theorem that decides it.

        Private computation record of :meth:`is_empty` and :meth:`an_element`:
        the pair of the emptiness answer (``True``, ``False`` or the
        proposition that the Mor is empty) and, for a nonempty Mor, the
        citation of what established nonemptiness.  No isometry is
        constructed here; :meth:`an_element` constructs one on request.

        The radical of a finite free ``ZZ``-lattice is saturated, so the
        lattice splits as its nondegenerate quotient and a zero-form free
        summand.  After comparing ranks and signatures, a degenerate pair
        is therefore isometric exactly when its radical quotients are.

        Over ZZ, after the invariant obstructions the decision compares the owned
        genera, ``L.genus() == M.genus()`` (equal signature and canonical
        ``ZZ_p``-symbols at every ``p | 2d``)
        [CS99, Ch. 15, §7, Thms 9-10; extraction
        ``references/literature/lattice-research/conway1999sphere.md``
        l.12139, l.12197, l.12251].  Inside one genus:

        - indefinite, rank at least 3: a spinor genus is one class
          [CS99, Ch. 15, Thm 14 (Eichler), l.12511].  With one improper
          spinor genus the Mor is nonempty with no further computation;
          with several, membership in one spinor genus is the criterion of
          [CS99, Ch. 15, Thm 15, l.12521-12529], decided by the one private
          adapter ``integer_lattices_are_isometric``;
        - indefinite, rank 2: comparison of the cycles of reduced binary
          forms [CS99, Ch. 15, §3.3, l.11569; Thm 1, l.11482], whose walk
          yields the equivalence matrix, cached by :meth:`_witness_matrix`;
        - definite: a genus whose mass ``sum_i 1/|O(L_i)|``
          [Conway--Sloane, *Low-dimensional lattices IV*, eq. (1);
          ``references/literature/lattice-research/conway1988mass.md``
          l.13-16] equals ``1/|O(L)|`` is the one class of ``L``; otherwise
          the exact equivalence search of :meth:`_witness_matrix` decides
          [CS99, Ch. 15, §10-§11, l.12775, l.12905].

        Over QQ and AA, finite-dimensional nondegenerate endpoints of equal dimension
        are isometric exactly when one embeds into the other. The embedding
        decision uses Witt cancellation, as stated in
        :meth:`LatticeEmbeddingMor._emptiness_decision`, independently of
        integral genera and without constructing an isometry.
        """
        domain = self.domain()
        codomain = self.codomain()
        if domain is codomain:
            return (False, "the identity of the lattice")
        undecided = AtomicProposition("is_empty", self)
        if (
            not domain.module_rank().is_finite()
            or not codomain.module_rank().is_finite()
        ):
            return (undecided, None)
        if domain.module_rank() != codomain.module_rank():
            return (True, None)
        if domain.signature_pair() != codomain.signature_pair():
            return (True, None)
        from sage_extensions.categories.rings.ring_foundation import (
            _owned_real_algebraic_numbers,
        )
        from sage_extensions.rings.real import RR

        if (
            domain.base_ring()
            in (_owned_rationals(), _owned_real_algebraic_numbers(), RR)
            and domain.is_nondegenerate()
            and codomain.is_nondegenerate()
        ):
            empty = domain.Emb(codomain).is_empty()
            assert empty is True or empty is False, (
                "Witt cancellation must decide isometry for these finite-dimensional nondegenerate field endpoints"
            )
            return (
                empty,
                None
                if empty
                else "Witt cancellation for nondegenerate spaces of equal dimension",
            )
        if (
            _engine_ring(domain.base_ring()) is not SageZZ
            or _engine_ring(codomain.base_ring()) is not SageZZ
        ):
            return (undecided, None)

        domain_gram, codomain_gram = self._engine_grams()
        if domain_gram == codomain_gram:
            return (False, "equal Gram tensors: the identity on the generators")
        rank = domain.module_rank()
        if int(rank.finite_value()) <= 1:
            return (True, None)
        if domain.is_nondegenerate() != codomain.is_nondegenerate():
            return (True, None)
        if not domain.is_nondegenerate():
            quotient_empty = (
                domain.radical_quotient().Isom(codomain.radical_quotient()).is_empty()
            )
            if quotient_empty is True:
                return (True, None)
            if quotient_empty is False:
                return (
                    False,
                    "isometric nondegenerate quotients and equal-rank split radicals",
                )
            return (undecided, None)
        if domain.is_even() != codomain.is_even():
            return (True, None)
        if domain.discriminant() != codomain.discriminant():
            return (True, None)

        if domain.genus() != codomain.genus():
            return (True, None)

        signature = domain.signature_pair()
        definite = signature.first() == 0 or signature.second() == 0
        match definite, int(rank.finite_value()) >= 3:
            case False, True:
                if domain.genus().spinor_genus_count() == domain.base_ring().one():
                    return (
                        False,
                        "one genus with one spinor genus is one class [CS99, Ch. 15, Thm 14]",
                    )
                if lattice_engines.isometric_within_genus(domain, codomain):
                    return (False, "one spinor genus [CS99, Ch. 15, Thms 14-15]")
                return (True, None)
            case False, False:
                if self._witness_matrix() is False:
                    return (True, None)
                return (
                    False,
                    "equivalent in the cycle classification of binary forms [CS99, Ch. 15, §3.3]",
                )
            case True, _:
                order = int(domain.orthogonal_group().cardinality())
                if (
                    domain.genus().mass() * domain.base_ring().fraction_field()(order)
                    == 1
                ):
                    return (
                        False,
                        "a genus of mass 1/|O(L)| is one class [Conway--Sloane, Low-dimensional lattices IV, eq. (1)]",
                    )
                if self._witness_matrix() is False:
                    return (True, None)
                return (
                    False,
                    "the exact equivalence search found an isometry [CS99, Ch. 15, §10-§11]",
                )

    @cached_method
    def _engine_grams(self):
        r"""The Gram matrices over Sage's ``ZZ`` of the two endpoints; private engine data of the decision."""
        return (
            _engine_component_matrix(self.domain().gram_tensor()).change_ring(SageZZ),
            _engine_component_matrix(self.codomain().gram_tensor()).change_ring(SageZZ),
        )

    @cached_method
    def _witness_matrix(self):
        r"""The equivalence matrix the deciding search produces, or ``False`` when it finds none.

        Private engine data, for a definite pair (the exact equivalence
        search) or an indefinite binary pair (the cycle
        walk of :func:`_binary_indefinite_isometry_matrix`).  Its columns
        are the coordinates of the images of the domain generators.
        """
        domain_gram, codomain_gram = self._engine_grams()
        signature = self.domain().signature_pair()
        positive, negative = signature.first(), signature.second()
        if positive == 0 or negative == 0:
            if (
                self.domain().base_ring() is _owned_integers()
                and self.codomain().base_ring() is _owned_integers()
            ):
                domain_gram.set_immutable()
                codomain_gram.set_immutable()
                return _definite_isometry_matrix(
                    domain_gram, codomain_gram, -1 if positive == 0 else 1
                )
            from sage_extensions.categories.lattice_engines import _oscar_lattices

            return _oscar_lattices.definite_isometry(
                self.domain().gram_tensor(), self.codomain().gram_tensor()
            )
        assert int(self.domain().module_rank()) == 2, (
            f"an equivalence search between {self.domain()} and {self.codomain()} is run here only for a definite or a binary pair"
        )
        return _binary_indefinite_isometry_matrix(domain_gram, codomain_gram)

    def _kneser_neighbour_isometry(self):
        r"""Return the isometry that the Kneser 2-neighbour route constructs, or ``None``.

        The route serves a pair of even unimodular indefinite ``ZZ``-lattices
        that both split as ``U + U + K`` in their represented
        decompositions, whose complements are even, unimodular and definite
        of equal rank: for rank-16 complements these are the two
        inequivalent even unimodular lattices ``E8(-1)^2`` and ``D16+(-1)``,
        the pair on which deciding ``2U + K`` by ``K`` fails.  Every
        decision below is a computation on the Gram matrices, and each
        source statement is cited with its printed page in Conway--Sloane,
        *Sphere Packings, Lattices and Groups*, 3rd ed.:

        - Preface to the Third Edition, Notes on Chapter 17, section
          ``Neighbours``, printed p. lv ([Kne4], [Ven2], [Wan96]): for ``u``
          in a unimodular ``L`` with ``1/2 u`` not in ``L`` and ``u.u`` in
          ``4Z``, the neighbour ``L'' = L_u + Z(1/2 u)`` is unimodular, all
          unimodular neighbours of ``L`` arise in this way, and ``L''`` is
          even exactly when ``u.u`` lies in ``8Z``.  The neighbour of the
          source's complement along the diagonal ``w = v + v`` of one
          norm-``-4``, divisibility-one vector ``v`` of one ``E8(-1)``
          summand is computed, not assumed: its Gram matrix comes from the
          sublattice ``K_w = {x in K : x . w even}`` and the half vector
          ``w/2``, and the class decision compares the order of its
          orthogonal group with the target complement's.

        - Ch. 26 sec. 1, printed p. 525: for an isotropic ``u`` of
          divisibility one in a unimodular Lorentzian lattice,
          ``(u^perp cap Lambda)/u`` is an integral unimodular Euclidean
          lattice.  With ``u = 2f + w + 2e`` in the first ``U + K``, the
          quotient is the neighbour of the previous item, so its class is
          the target complement's; the member ``M1 = u^perp cap z^perp`` of
          the split exhibits it.

        - Ch. 17 sec. 1, printed pp. 421-422: neighbours are the lattices
          whose intersection has index 2 in each, and the orbits of
          primitive norm-0 vectors correspond to the even unimodular
          lattices of the complement.  The new basis
          ``(u, z, M1, e_b, f_b)`` of the source and the images
          ``(e_a', f_a', T16, e_b', f_b')`` compose into the column matrix
          of the isometry, and its equation is verified exactly before the
          witness is returned.

        The route returns ``None`` outside its scope, leaving the pair to
        the port.
        """
        from math import gcd

        from sage.modules.free_module_element import vector as engine_vector
        from sage.quadratic_forms.quadratic_form import QuadraticForm

        from sage_extensions.categories.lattices import Lattices

        domain = self.domain()
        codomain = self.codomain()
        if (
            _engine_ring(domain.base_ring()) is not SageZZ
            or _engine_ring(codomain.base_ring()) is not SageZZ
        ):
            return None
        if not domain.is_even() or not codomain.is_even():
            return None
        if not domain.is_nondegenerate() or not codomain.is_nondegenerate():
            return None
        if int(domain.module_rank()) != int(codomain.module_rank()):
            return None
        signature = domain.signature_pair()
        if signature.first() == 0 or signature.second() == 0:
            return None

        from sage_extensions.categories.modules.pure.modules import BiproductModules

        if domain not in BiproductModules(
            domain.base_ring()
        ) or codomain not in BiproductModules(codomain.base_ring()):
            return None
        try:
            domain_planes = (domain.biproduct_factor(0), domain.biproduct_factor(1))
            codomain_planes = (
                codomain.biproduct_factor(0),
                codomain.biproduct_factor(1),
            )
            domain_complement = domain.biproduct_factor(2)
            codomain_complement = codomain.biproduct_factor(2)
        except (IndexError, KeyError):
            return None
        for plane in domain_planes + codomain_planes:
            if int(plane.module_rank()) != 2 or not plane.is_unimodular():
                return None
            if tuple(int(value) for value in plane.signature_pair()) != (1, 1):
                return None
        for complement in (domain_complement, codomain_complement):
            signature = complement.signature_pair()
            if signature.first() != 0 and signature.second() != 0:
                return None
            if not complement.is_even() or not complement.is_unimodular():
                return None
        if int(domain_complement.module_rank()) != int(
            codomain_complement.module_rank()
        ):
            return None

        def _splits_as_two_e8_sums(complement):
            try:
                factors = (
                    complement.biproduct_factor(0),
                    complement.biproduct_factor(1),
                )
            except (IndexError, KeyError):
                return False
            for factor in factors:
                if (
                    int(factor.module_rank()) != 8
                    or not factor.is_unimodular()
                    or not factor.is_even()
                ):
                    return False
                signature = factor.signature_pair()
                if signature.first() != 0 and signature.second() != 0:
                    return False
            return True

        if _splits_as_two_e8_sums(domain_complement):
            source, target = domain, codomain
            invert = False
        elif _splits_as_two_e8_sums(codomain_complement):
            source, target = codomain, domain
            invert = True
        else:
            return None

        source_gram = _engine_component_matrix(source.gram_tensor()).change_ring(SageZZ)
        target_gram = _engine_component_matrix(target.gram_tensor()).change_ring(SageZZ)
        rank = int(source.module_rank())
        gram8 = source_gram.matrix_from_rows_and_columns(range(4, 12), range(4, 12))
        complement_gram = source_gram.matrix_from_rows_and_columns(
            range(4, rank), range(4, rank)
        )
        target_complement_gram = target_gram.matrix_from_rows_and_columns(
            range(4, rank), range(4, rank)
        )
        target_order = QuadraticForm(
            SageZZ, -target_complement_gram
        ).number_of_automorphisms()

        shell = QuadraticForm(SageZZ, -gram8).short_vector_list_up_to_length(4)[2]
        chosen = None
        for coordinates in shell:
            v = engine_vector(SageZZ, list(coordinates))
            if gcd(*(int(entry) for entry in gram8 * v)) != 1:
                continue
            w = engine_vector(SageZZ, list(v) + list(v))
            square = int(w * complement_gram * w)
            if square % 8:
                continue
            try:
                neighbour = _kneser_neighbour_gram(complement_gram, w)
            except ValueError:
                continue
            entries = neighbour.list()
            if not all(entry in SageZZ for entry in entries):
                continue
            order = QuadraticForm(
                SageZZ, -neighbour.change_ring(SageZZ)
            ).number_of_automorphisms()
            if order == target_order:
                chosen = (w, -square // 4)
                break
        if chosen is None:
            return None
        w, coefficient = chosen

        u = engine_vector(SageZZ, [coefficient, 2, 0, 0] + list(w))
        pairings = source_gram * u
        if int(pairings * u) != 0 or gcd(*(int(entry) for entry in pairings)) != 1:
            return None

        system = engine_matrix(SageZZ, [list(pairings)])
        _, _, V = system.smith_form()
        z0 = V.column(0)
        if pairings * z0 == -1:
            z0 = -z0
        if pairings * z0 != 1:
            return None
        square_z0 = int(z0 * source_gram * z0)
        if square_z0 % 2:
            return None
        z = z0 - SageZZ(square_z0 // 2) * u
        if int(z * source_gram * u) != 1 or int(z * source_gram * z) != 0:
            return None

        conditions = engine_matrix(
            SageZZ,
            [
                list(pairings),
                list(z * source_gram),
                [0, 0, 1, 0] + [0] * (rank - 4),
                [0, 0, 0, 1] + [0] * (rank - 4),
            ],
        )
        member = engine_matrix(
            SageZZ, [list(row) for row in conditions.right_kernel().basis()]
        )
        if member.nrows() != rank - 4 or member.rank() != rank - 4:
            return None
        member_gram = member * source_gram * member.transpose()

        member_lattice = Lattices(SageZZ)([list(row) for row in member_gram])
        target_lattice = Lattices(SageZZ)([list(row) for row in target_complement_gram])
        witness = member_lattice.Isom(target_lattice).an_element()
        rows = []
        for generator in member_lattice.module_generators():
            image = witness(generator)
            rows.append(
                [
                    int(image.to_vector()(label))
                    for label in target_lattice.module_generating_set()
                ]
            )
        definite = engine_matrix(SageZZ, rows)
        if definite * target_complement_gram * definite.transpose() != member_gram:
            return None

        new_basis = [list(u), list(z)] + [list(row) for row in member.rows()]
        new_basis += [[0, 0, 1, 0] + [0] * (rank - 4), [0, 0, 0, 1] + [0] * (rank - 4)]
        change = engine_matrix(SageZZ, [list(column) for column in zip(*new_basis)])
        if abs(int(change.det())) != 1:
            return None
        images = [[1, 0, 0, 0] + [0] * (rank - 4), [0, 1, 0, 0] + [0] * (rank - 4)]
        images += [
            [0, 0, 0, 0] + list(definite.row(index)) for index in range(rank - 4)
        ]
        images += [[0, 0, 1, 0] + [0] * (rank - 4), [0, 0, 0, 1] + [0] * (rank - 4)]
        placed = (
            engine_matrix(SageZZ, [list(column) for column in zip(*images)])
            * change.inverse()
        )
        if placed.transpose() * target_gram * placed != source_gram:
            return None
        return self._isometry_from_column_matrix(placed.inverse() if invert else placed)

    def an_element(self):
        r"""Return an isometry, constructed on request after the decision.

        The engine's matrix is an untrusted answer; the isometry's own
        form-square validator checks it under strict checking (OWN-22).

        Over QQ, after deciding existence, the complete rational embedding
        iterator finds a witness. Over AA and RR, matching
        diagonal signs gives the map and its reciprocal-scale inverse
        directly. Equal finite dimensions make the matching bijective;
        retain both module maps in the module core. No integral Gram
        conversion or rational-point enumeration over AA is involved.

        EXAMPLES::

            sage: T = Lattices(QQ)([[QQ(1)/4]])
            sage: L = Lattices(QQ)([[1]])
            sage: phi = T.Isom(L).an_element()
            sage: assert phi.domain() is T and phi.codomain() is L
            sage: assert L.gram_tensor().pullback(phi) == T.gram_tensor()
            sage: assert all(phi.inverse()(phi(v)) == v for v in T.module_generators())
            sage: assert all(phi(phi.inverse()(v)) == v for v in L.module_generators())
            sage: assert Lattices(QQ)([[3]]).Isom(L).is_empty() is True
            sage: j = T.Emb(L).an_element()
            sage: assert L.gram_tensor().pullback(j) == T.gram_tensor()
            sage: A = Lattices(AA)([[3]])
            sage: B = Lattices(AA)([[1]])
            sage: psi = A.Isom(B).an_element()
            sage: assert B.gram_tensor().pullback(psi) == A.gram_tensor()
            sage: assert all(psi.inverse()(psi(v)) == v for v in A.module_generators())
            sage: assert all(psi(psi.inverse()(v)) == v for v in B.module_generators())
            sage: assert Lattices(AA)([[-1]]).Isom(B).is_empty() is True
            sage: A = Lattices(RR).Nondegenerate()([[RR.pi()]])
            sage: B = Lattices(RR).Nondegenerate()([[4*RR.pi()]])
            sage: rho = A.Isom(B).an_element()
            sage: assert rho.domain() is A and rho.codomain() is B
            sage: assert all(rho.inverse()(rho(v)) == v for v in A.module_generators())
            sage: assert all(rho(rho.inverse()(v)) == v for v in B.module_generators())
        """
        empty, reason = self._isometry_decision()
        assert empty is True or empty is False, (
            f"cannot decide whether {self.domain()} and {self.codomain()} are isometric, so no isometry between them can be returned"
        )
        if empty:
            raise ValueError(
                f"there is no isometry from {self.domain()} to {self.codomain()}: the lattices are not isometric"
            )
        domain = self.domain()
        codomain = self.codomain()
        if domain is codomain:
            return self.identity()
        from sage_extensions.categories.rings.ring_foundation import (
            _owned_real_algebraic_numbers,
        )
        from sage_extensions.rings.real import RR

        if domain.base_ring() in (_owned_real_algebraic_numbers(), RR):
            return self._real_embedding()
        if domain.base_ring() is _owned_rationals():
            embeddings = domain.Emb(codomain)
            embedding = next(iter(embeddings))
            forward = embedding.module_morphism()
            inverse = forward.inverse()
            module_isomorphism = (
                domain.module_category()
                .Core()
                .Mor(domain, codomain)(
                    forward,
                    inverse,
                )
            )
            return self.element_class(self, module_isomorphism)
        domain_gram, codomain_gram = self._engine_grams()
        if domain_gram == codomain_gram:
            return self._isometry_from_column_matrix(domain_gram.parent().one())
        signature = domain.signature_pair()
        if domain.is_nondegenerate() and (
            signature.first() == 0
            or signature.second() == 0
            or int(domain.module_rank()) == 2
        ):
            transformation = self._witness_matrix()
            assert transformation is not False, (
                f"{domain} and {codomain} are isometric by {reason}, but the equivalence search found no isometry"
            )
            return self._isometry_from_column_matrix(transformation)

        neighbour = self._kneser_neighbour_isometry()
        if neighbour is not None:
            return neighbour

        from sage_extensions.categories.lattices import Lattices
        from sage_indefinite_port.indefinite.marked_lattices import isometry

        witness = isometry(Lattices(domain.base_ring()), domain, codomain)
        assert witness is not None, (
            f"{domain} and {codomain} are isometric by {reason}, but sage-indefinite-port constructed no isometry between them"
        )
        return witness

    def description(self) -> str:
        r"""Return the automorphism group's name, for a timing record's input.

        The automorphism group of a lattice is ``O(L)`` -- the name
        :meth:`...Lattices.ParentMethods.orthogonal_group` gives it, and the
        name its rendering begins with -- and the lattice is named beside it in
        the same record, so this states the group and not its domain.

        Only the automorphism group states a name here.  The isometries between
        two lattices are not a group and no record names them: the one reader,
        :func:`sage_extensions.categories._lattice._group_label`, is asked for
        the group an orbit row is taken under, and an orbit row is taken under
        automorphisms of the lattice it is computed on.  A name for the
        two-lattice family would be a branch nothing reaches.
        """
        assert self.domain() is self.codomain(), (
            f"only the automorphism group states a description, but this family is "
            f"the isometries from {self.domain()} to {self.codomain()}"
        )
        return "O(L)"

    def _repr_(self):
        if self.domain() is self.codomain():
            return f"Orthogonal group O({self.domain()})"
        return f"Isom({self.domain()}, {self.codomain()})"


class _LatticeCore(_CoreCategory):
    r"""The core of ``Lattices(R)``: its Mor objects are the isometry Mors ``Isom(L, M)``."""

    def Mor(self, domain, codomain) -> LatticeIsometryMor:
        return _lattice_isometry_mor(domain, codomain)


@_weak_address_registry
def _lattice_mor(domain, codomain) -> LatticeMor:
    ring = domain.base_ring()
    if codomain.base_ring() != ring:
        raise ValueError(
            f"no lattice morphisms from {domain} to {codomain}: {domain} is over {ring} and {codomain} is over {codomain.base_ring()}, not the same base ring"
        )
    return domain.lattice_category().Mor(domain, codomain)


@_weak_address_registry
def _lattice_embedding_mor(domain, codomain) -> LatticeEmbeddingMor:
    ring = domain.base_ring()
    if codomain.base_ring() != ring:
        raise ValueError(
            f"no lattice embeddings of {domain} into {codomain}: {domain} is over {ring} and {codomain} is over {codomain.base_ring()}, not the same base ring"
        )
    return domain.lattice_category().Mono(domain, codomain)


@_weak_address_registry
def _lattice_isometry_mor(domain, codomain) -> LatticeIsometryMor:
    ring = domain.base_ring()
    if codomain.base_ring() != ring:
        raise ValueError(
            f"no lattice isometries from {domain} to {codomain}: {domain} is over {ring} and {codomain} is over {codomain.base_ring()}, not the same base ring"
        )
    category = domain.lattice_category()
    return (
        category.Aut(domain) if domain is codomain else category.Iso(domain, codomain)
    )


__all__ = [
    "LatticeEmbedding",
    "LatticeEmbeddingMor",
    "LatticeMor",
    "LatticeIsometry",
    "LatticeIsometryMor",
    "LatticeMorphism",
]
