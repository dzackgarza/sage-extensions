r"""The Gaussian unipotent group of J = antidiag(1,1,1).

On Z[i]^3 with the standard frame, n(Z,T) is integral iff Z and T - N(Z)/2 lie
in Z[i]. T is purely imaginary, so N(Z) is even: Z lies in (1+i)Z[i], and the
centre is Zi. In the frame diag(1/2,1,2), the same conjugation by the frame
gives Z in 2(1+i)Z[i] and centre 4Zi, and n(1+i,i) is rejected.
"""

import pytest

from sage_extensions.all import *
from sage.matrix.constructor import matrix as sage_matrix
from sage.matrix.special import identity_matrix as _sage_identity
from sage.rings.number_field.number_field import CyclotomicField as SageCyclotomicField
from sage_extensions.categories.hermitian_lattices import HermitianLattice, HermitianWittFrame
from sage.rings.integer_ring import ZZ as SZZ
from sage.rings.rational_field import QQ as SQQ
from sage.rings.integer_ring import ZZ as SZZ
from sage.rings.rational_field import QQ as SQQ


def _gaussian():
    field = SageCyclotomicField(4)
    i = field.gen()
    one, zero = field.one(), field.zero()
    gram = sage_matrix(field, 3, 3, [zero, zero, one, zero, one, zero, one, zero, zero])
    return field, i, HermitianLattice((one, i), gram), sage_matrix(field, 1, 1, [one])


def _frame(field, lattice, middle, first, last):
    half = sage_matrix(field, 3, 3, [first, field.zero(), field.zero(), field.zero(), field.one(), field.zero(), field.zero(), field.zero(), last])
    return HermitianWittFrame(lattice, half, middle, int(1))


def _parameters(field, Z, T):
    return sage_matrix(field, 1, 1, [Z]), sage_matrix(field, 1, 1, [T])


def test_source_gaussian_unipotent_has_the_stated_matrix_and_law():
    field, i, lattice, middle = _gaussian()
    frame = _frame(field, lattice, middle, field.one(), field.one())
    one = field.one()
    first = _parameters(field, one + i, i)
    second = _parameters(field, one - i, field.zero())
    n = frame.unipotent(*first)
    assert n == sage_matrix(field, 3, 3, [one, -(one - i), -one + i, field.zero(), one, one + i, field.zero(), field.zero(), one])
    assert n.conjugate_transpose() * frame.j() * n == frame.j()
    assert n.det() == one
    product = frame.compose(first, second)
    assert frame.unipotent(*product) == n * frame.unipotent(*second)
    assert product[1] != first[1] + second[1]


def test_levi_conjugation_matches_matrices():
    field, i, lattice, middle = _gaussian()
    frame = _frame(field, lattice, middle, field.one(), field.one())
    A = sage_matrix(field, 1, 1, [i])
    U = sage_matrix(field, 1, 1, [-field.one()])
    parameters = _parameters(field, field.one() + i, i)
    levi = frame.levi(A, U)
    assert levi * frame.unipotent(*parameters) * ~levi == frame.unipotent(*frame.conjugate(A, U, parameters))


def _z_lattice(field, generators):
    rows = [list(pair[0][0, 0].vector()) for pair in generators]
    return sage_matrix(SQQ, rows)


def test_integral_kernel_of_the_standard_frame():
    field, i, lattice, middle = _gaussian()
    frame = _frame(field, lattice, middle, field.one(), field.one())
    generators, centre = frame.integral_unipotent_kernel()
    assert all(frame.preserves_lattice(frame.unipotent(*pair)) for pair in generators + centre)
    assert len(centre) == int(1) and centre[0][1][0, 0] in (i, -i)
    rows = _z_lattice(field, generators)
    assert int(rows.change_ring(SZZ).echelon_form()[:2].det().abs()) == int(2)
    assert frame.preserves_lattice(frame.unipotent(*_parameters(field, field.one() + i, i)))
    assert not frame.preserves_lattice(frame.unipotent(*_parameters(field, field.one(), field.zero())))


def test_nonstandard_frame_rejects_the_rational_unitary():
    field, i, lattice, middle = _gaussian()
    half = field.one() / field(int(2))
    frame = _frame(field, lattice, middle, half, field(int(2)))
    candidate = frame.unipotent(*_parameters(field, field.one() + i, i))
    assert candidate.conjugate_transpose() * frame.j() * candidate == frame.j()
    assert not frame.preserves_lattice(candidate)
    generators, centre = frame.integral_unipotent_kernel()
    assert int(_z_lattice(field, generators).change_ring(SZZ).echelon_form()[:2].det().abs()) == int(8)
    assert centre[0][1][0, 0] in (field(int(4)) * i, field(int(-4)) * i)


def test_levi_image_of_the_standard_frame_is_all_sixteen_pairs():
    field, i, lattice, middle = _gaussian()
    frame = _frame(field, lattice, middle, field.one(), field.one())
    units = [i**k for k in range(4)]
    pairs = [(sage_matrix(field, 1, 1, [a]), sage_matrix(field, 1, 1, [b])) for a in units for b in units]
    assert sum(1 for _ in frame.liftable_levi_image(pairs)) == 16


def test_witt_frame_of_a_null_vector_in_the_odd_lattice_has_centre_zi():
    r"""On diag(1,1,-1) with v = (1,0,1), n(0,T) is y -> y + T B(v,y) v with B(v,y) = y_1 - y_3, integral iff T lies in Z[i]; T is skew, so T in Zi."""
    field = SageCyclotomicField(4)
    i = field.gen()
    one, zero = field.one(), field.zero()
    lattice = HermitianLattice((one, i), sage_matrix(field, 3, 3, [one, zero, zero, zero, one, zero, zero, zero, -one]))
    frame = lattice.witt_frame([[one, zero, one]])
    generators, centre = frame.integral_unipotent_kernel()
    assert len(centre) == int(1)
    assert centre[0][1][0, 0] in (i, -i)
    assert all(frame.preserves_lattice(frame.unipotent(*pair)) for pair in generators + centre)


def test_rank_two_isotropic_frame_has_rank_four_centre():
    r"""Skew T in M_2(Z[i]): diagonal in Zi, off-diagonal b in Z[i]. The frame has no middle."""
    field = SageCyclotomicField(4)
    i = field.gen()
    one, zero = field.one(), field.zero()
    gram = sage_matrix(field, 4, 4, [zero, zero, one, zero, zero, zero, zero, one, one, zero, zero, zero, zero, one, zero, zero])
    lattice = HermitianLattice((one, i), gram)
    frame = lattice.witt_frame([[one, zero, zero, zero], [zero, one, zero, zero]])
    generators, centre = frame.integral_unipotent_kernel()
    assert len(centre) == int(4)
    assert all(frame.preserves_lattice(frame.unipotent(*pair)) for pair in centre)
    half = _skew(field, i / field(int(2)))
    assert not frame.preserves_lattice(frame.unipotent(sage_matrix(field, 0, 2), half))


def _skew(field, value):
    return sage_matrix(field, 2, 2, [value, field.zero(), field.zero(), field.zero()])


@pytest.mark.hard_computation(push_case="test_glued_gaussian_line_has_a_levi_image_of_index_two")
def test_glued_eisenstein_line_has_a_proper_liftable_levi_image():
    r"""L = <e, theta f, w, (e+w)/theta> with h(w,w) = 9: a unit pair lifts iff a = u mod theta.

    A lift l(a,u) n(Z,T) preserves w, so w + Z e lies in L and Z is integral.
    Integrality of the image of theta f makes theta Z^bar / 9 lie in
    theta^{-1} O, so Z is divisible by theta. The image of the glue vector
    is then in L exactly when a = u modulo theta. For such pairs l(a,u)
    preserves L. Units map onto {1,-1} modulo theta, so 18 of 36 pairs lift.
    """
    field = SageCyclotomicField(int(3))
    omega = field.gen()
    theta = omega - omega.conjugate()
    middle = field(int(9))
    zero, one = field.zero(), field.one()
    witt = sage_matrix(field, int(3), int(3), [zero, zero, one, zero, middle, zero, one, zero, zero])
    basis = sage_matrix(field, int(3), int(3), [one, theta**int(-1), zero, zero, theta**int(-1), zero, zero, zero, theta])
    gram = basis.conjugate_transpose() * witt * basis
    lattice = HermitianLattice((field.one(), omega), gram.transpose())
    frame = HermitianWittFrame(lattice, ~basis, sage_matrix(field, int(1), int(1), [middle]), int(1))
    units = [(-omega) ** int(k) for k in range(int(6))]
    pairs = [(sage_matrix(field, int(1), int(1), [a]), sage_matrix(field, int(1), int(1), [u])) for a in units for u in units]
    assert len(frame.levi_candidates()) == int(36)
    assert len(frame.levi_image()) == int(18)
    image = frame.liftable_levi_image(pairs)
    expected = [pair for pair in pairs if ((pair[0][int(0), int(0)] - pair[1][int(0), int(0)]) / theta).is_integral()]
    assert len(expected) == int(18)
    assert list(image) == expected


@pytest.mark.hard_computation(push_case="test_glued_gaussian_line_has_a_levi_image_of_index_two")
def test_glued_eisenstein_line_schreier_index_matches_the_hand_count():
    r"""The glued line above: pairs with a = u mod theta have index 2 in mu_6 x mu_6."""
    field = SageCyclotomicField(int(3))
    omega = field.gen()
    theta = omega - omega.conjugate()
    middle = field(int(9))
    zero, one = field.zero(), field.one()
    witt = sage_matrix(field, int(3), int(3), [zero, zero, one, zero, middle, zero, one, zero, zero])
    basis = sage_matrix(field, int(3), int(3), [one, theta**int(-1), zero, zero, theta**int(-1), zero, zero, zero, theta])
    gram = basis.conjugate_transpose() * witt * basis
    lattice = HermitianLattice((field.one(), omega), gram.transpose())
    frame = HermitianWittFrame(lattice, ~basis, sage_matrix(field, int(1), int(1), [middle]), int(1))
    index, generators = frame.levi_image_schreier()
    assert int(index) == int(2)
    assert all(((a[int(0), int(0)] - u[int(0), int(0)]) / theta).is_integral() for a, u in generators)
    identity = (sage_matrix(field, int(1), int(1), [one]), sage_matrix(field, int(1), int(1), [one]))
    known = [identity]
    frontier = [identity]
    while frontier:
        a, u = frontier.pop()
        for g, h in generators:
            image = (a * g, u * h)
            if image not in known:
                known.append(image)
                frontier.append(image)
    assert len(known) == int(18)


def test_split_gaussian_line_lifts_every_candidate():
    r"""Z[i]^3 with J = antidiag(1,1,1) splits as a hyperbolic plane and <1>, so all 4 x 4 unit pairs lift."""
    field = SageCyclotomicField(int(4))
    zero, one = field.zero(), field.one()
    witt = sage_matrix(field, int(3), int(3), [zero, zero, one, zero, one, zero, one, zero, zero])
    lattice = HermitianLattice((one, field.gen()), witt)
    frame = HermitianWittFrame(lattice, witt.parent().identity_matrix(), sage_matrix(field, int(1), int(1), [one]), int(1))
    assert sum(1 for _ in frame.levi_candidates()) == 16
    assert sum(1 for _ in frame.levi_image()) == 16


@pytest.mark.hard_computation(push_case="test_glued_gaussian_line_has_a_levi_image_of_index_two")
def test_glued_eisenstein_line_stabilizers_have_the_hand_levi_counts():
    r"""A = 1 forces u = 1 modulo theta, which three of the six units satisfy."""
    field = SageCyclotomicField(int(3))
    omega = field.gen()
    theta = omega - omega.conjugate()
    zero, one = field.zero(), field.one()
    middle = field(int(9))
    witt = sage_matrix(field, int(3), int(3), [zero, zero, one, zero, middle, zero, one, zero, zero])
    basis = sage_matrix(field, int(3), int(3), [one, theta**int(-1), zero, zero, theta**int(-1), zero, zero, zero, theta])
    gram = basis.conjugate_transpose() * witt * basis
    lattice = HermitianLattice((field.one(), omega), gram.transpose())
    inverse = ~basis
    frame = HermitianWittFrame(lattice, inverse, sage_matrix(field, int(1), int(1), [middle]), int(1))
    assert len(frame.pointwise_levi_image()) == int(3)
    isotropic = inverse.column(int(0))
    form = gram
    for generator in frame.stabilizer_generators(True):
        assert generator * isotropic == isotropic
        assert generator.conjugate_transpose() * form * generator == form
        assert all(entry.is_integral() for entry in generator.list())
        assert all(entry.is_integral() for entry in (~generator).list())


def test_a_split_rank_two_isotropic_sublattice_lifts_all_of_the_levi():
    r"""Z[i]^5 splits as two hyperbolic planes and <1>, so the image is all of GL_2 x U(1).

    The moves are 4 elementary matrices, 4 diagonal units and the 4 elements of U(1).
    """
    field = SageCyclotomicField(int(4))
    zero, one = field.zero(), field.one()
    rows = [[zero] * int(5) for _ in range(int(5))]
    for row, column in ((int(0), int(3)), (int(1), int(4)), (int(2), int(2)), (int(3), int(0)), (int(4), int(1))):
        rows[row][column] = one
    witt = sage_matrix(field, rows)
    lattice = HermitianLattice((one, field.gen()), witt)
    frame = HermitianWittFrame(lattice, witt.parent().identity_matrix(), sage_matrix(field, int(1), int(1), [one]), int(2))
    index, generators = frame.levi_image_schreier()
    assert index == int(1)
    assert len(generators) == int(12)



def test_flag_levi_on_a_split_rank_two_frame():
    r"""Z[i]^5 with J standard: every pair lifts, so the Borel subgroup of GL_2(Z[i]) x U(K) has index 1.
    Each returned A is upper triangular with unit diagonal entries."""
    field = SageCyclotomicField(int(4))
    zero, one = field.zero(), field.one()
    J = sage_matrix(field, int(5), int(5), [zero, zero, zero, one, zero, zero, zero, zero, zero, one, zero, zero, one, zero, zero, one, zero, zero, zero, zero, zero, one, zero, zero, zero])
    lattice = HermitianLattice((one, field.gen()), J)
    frame = HermitianWittFrame(lattice, _sage_identity(field, int(5)), sage_matrix(field, int(1), int(1), [one]), int(2))
    index, generators = frame.levi_image_schreier((int(1), int(1)))
    assert int(index) == int(1)
    assert all(a[int(1), int(0)] == zero for a, _u in generators)
    assert any(a[int(0), int(1)] != zero for a, _u in generators)
    units = set(field.roots_of_unity())
    assert all(a[int(0), int(0)] in units and a[int(1), int(1)] in units for a, _u in generators)


def _assert_unitary_integral(lattice, g):
    form = lattice.gram_matrix().transpose()
    assert g.conjugate_transpose() * form * g == form
    assert all(entry.is_integral() for entry in g.list())
    assert all(entry.is_integral() for entry in (~g).list())


def _vector(field, *entries):
    return sage_matrix(field, len(entries), int(1), [field(int(x)) if isinstance(x, int) else x for x in entries])


def test_transporter_carries_the_standard_line_to_the_opposite_line():
    r"""On Z[i]^3 with J = antidiag(1,1,1), the permutation e1 <-> e3 is integral unitary, so a transporter exists."""
    field, i, lattice, middle = _gaussian()
    one, zero = field.one(), field.zero()
    g = lattice.isotropic_transporter([[one, zero, zero]], [[zero, zero, one]])
    _assert_unitary_integral(lattice, g)
    image = g * _vector(field, one, zero, zero)
    assert image[0, 0] == zero and image[1, 0] == zero and image[2, 0] in [i**int(k) for k in range(int(4))]


def test_transporter_to_a_translated_null_vector():
    r"""n(1+i, 0) sends e3 to (-1, 1+i, 1), integral since N(1+i)/2 = 1, so the based transporter exists."""
    field, i, lattice, middle = _gaussian()
    one, zero = field.one(), field.zero()
    target = [-one, one + i, one]
    based = lattice.isotropic_transporter([[zero, zero, one]], [target], based=True)
    _assert_unitary_integral(lattice, based)
    assert based * _vector(field, zero, zero, one) == _vector(field, *target)
    setwise = lattice.isotropic_transporter([[zero, zero, one]], [target])
    _assert_unitary_integral(lattice, setwise)
    assert setwise * _vector(field, zero, zero, one) in [i**int(k) * _vector(field, *target) for k in range(int(4))]


def test_transporter_on_the_eisenstein_antidiagonal_lattice():
    r"""On Z[omega]^3 with J = antidiag(1,1,1), the permutation e1 <-> e3 is integral unitary."""
    field = SageCyclotomicField(int(3))
    one, zero = field.one(), field.zero()
    lattice = HermitianLattice((one, field.gen()), sage_matrix(field, int(3), int(3), [zero, zero, one, zero, one, zero, one, zero, zero]))
    g = lattice.isotropic_transporter([[one, zero, zero]], [[zero, zero, one]])
    _assert_unitary_integral(lattice, g)
    assert g * _vector(field, one, zero, zero) in [unit * _vector(field, zero, zero, one) for unit in field.roots_of_unity()]


def test_no_transporter_between_lines_of_different_pairing_ideals():
    r"""Basis b1, b2, b3 with h(b1,b2) = p = 1+i, h(b1,b3) = 1, h(b2,b3) = p, h(b3,b3) = 1, det = -2.

    b1 and b2 are primitive and null. The ideal h(b, L) is an isometry invariant of the line of a
    primitive b: h(b1, L) = (1) contains h(b1,b3) = 1, and h(b2, L) = (p). So no isometry
    carries one line to the other, while the identity carries b1 to itself.
    """
    field = SageCyclotomicField(int(4))
    i = field.gen()
    one, zero = field.one(), field.zero()
    p = one + i
    gram = sage_matrix(field, int(3), int(3), [zero, p, one, p.conjugate(), zero, p, one, p.conjugate(), one])
    lattice = HermitianLattice((one, i), gram)
    first, second = [one, zero, zero], [zero, one, zero]
    assert lattice.isotropic_transporter([first], [second]) is None
    assert lattice.isotropic_transporter([first], [second], based=True) is None
    _assert_unitary_integral(lattice, lattice.isotropic_transporter([first], [first]))


def _split_rank_two():
    field = SageCyclotomicField(int(4))
    zero, one = field.zero(), field.one()
    J = sage_matrix(field, int(5), int(5), [zero, zero, zero, one, zero, zero, zero, zero, zero, one, zero, zero, one, zero, zero, one, zero, zero, zero, zero, zero, one, zero, zero, zero])
    lattice = HermitianLattice((one, field.gen()), J)
    return field, lattice, HermitianWittFrame(lattice, J.parent().identity_matrix(), sage_matrix(field, int(1), int(1), [one]), int(2))


def test_transporter_of_rank_two_sublattices_and_flags():
    r"""On the split Z[i]^5, swapping e1 <-> e4 fixes e2 and carries <e1, e2> to <e4, e2> and the flag e1 < <e1, e2> to e4 < <e4, e2>."""
    field, lattice, _ = _split_rank_two()
    one, zero = field.one(), field.zero()
    e = lambda k: [one if j == int(k) else zero for j in range(int(5))]
    source, target = [e(0), e(1)], [e(3), e(1)]
    g = lattice.isotropic_transporter(source, target)
    _assert_unitary_integral(lattice, g)
    image = g * sage_matrix(field, source).transpose()
    assert all(image[row, column] == zero for row in (int(0), int(2), int(4)) for column in range(int(2)))
    assert image[[int(3), int(1)], :].det() in [field.gen()**int(k) for k in range(int(4))]
    flag = lattice.isotropic_transporter(source, target, blocks=(int(1), int(1)))
    _assert_unitary_integral(lattice, flag)
    first = flag * _vector(field, *source[0])
    assert all(first[row, 0] == zero for row in range(int(5)) if row != int(3))
    assert first[int(3), 0].norm() == one


def test_induced_action_on_the_diagonal_lattice():
    r"""On diag(1,1,-1) with v = (1,0,1): diag(-1,1,-1) sends v to -v and fixes e2, so (A,U) = (-1, 1); diag(1,-1,1) gives (1, -1)."""
    field = SageCyclotomicField(int(4))
    i = field.gen()
    one, zero = field.one(), field.zero()
    lattice = HermitianLattice((one, i), sage_matrix(field, int(3), int(3), [one, zero, zero, zero, one, zero, zero, zero, -one]))
    frame = lattice.witt_frame([[one, zero, one]])
    negate_line = sage_matrix(field, int(3), int(3), [-one, zero, zero, zero, one, zero, zero, zero, -one])
    negate_middle = sage_matrix(field, int(3), int(3), [one, zero, zero, zero, -one, zero, zero, zero, one])
    singleton = lambda value: sage_matrix(field, int(1), int(1), [value])
    assert frame.induced_action(negate_line) == (singleton(-one), singleton(one))
    assert frame.induced_action(negate_middle) == (singleton(one), singleton(-one))
    assert frame.induced_action(negate_line * negate_middle) == (singleton(-one), singleton(-one))


def test_induced_action_of_witt_coordinates_on_the_gaussian_frame():
    r"""On Z[i]^3 with J: diag(1,i,1) acts by i on I^perp/I and 1 on I; n(1+i,i) acts trivially on both."""
    field, i, lattice, middle = _gaussian()
    frame = _frame(field, lattice, middle, field.one(), field.one())
    one, zero = field.one(), field.zero()
    twist = sage_matrix(field, int(3), int(3), [one, zero, zero, zero, i, zero, zero, zero, one])
    singleton = lambda value: sage_matrix(field, int(1), int(1), [value])
    assert frame.induced_action(twist) == (singleton(one), singleton(i))
    assert frame.induced_action(frame.unipotent(*_parameters(field, one + i, i))) == (singleton(one), singleton(one))


def _glued_eisenstein():
    field = SageCyclotomicField(int(3))
    omega = field.gen()
    theta = omega - omega.conjugate()
    middle = field(int(9))
    zero, one = field.zero(), field.one()
    witt = sage_matrix(field, int(3), int(3), [zero, zero, one, zero, middle, zero, one, zero, zero])
    basis = sage_matrix(field, int(3), int(3), [one, theta**int(-1), zero, zero, theta**int(-1), zero, zero, zero, theta])
    gram = basis.conjugate_transpose() * witt * basis
    lattice = HermitianLattice((one, omega), gram.transpose())
    return field, theta, lattice, HermitianWittFrame(lattice, ~basis, sage_matrix(field, int(1), int(1), [middle]), int(1))


def test_glued_gaussian_line_has_a_levi_image_of_index_two():
    r"""L = <e, 2f, w, (e+w)/2> over Z[i] with h(w,w) = 8: a unit pair lifts iff a = u mod 2.

    A lift l(a,u) n(Z,T) moves (e+w)/2 by ((a-u)e + ...)/2, and Z cannot absorb it, because
    h((e+w)/2, (e+w)/2) = 2 makes the glued line no orthogonal summand.  The units 1, -1 agree modulo 2,
    and so do i, -i, while 1 and i do not, so the liftable pairs have index 2 in mu_4 x mu_4.  With
    a = 1 the two units u = 1, -1 remain.
    """
    field = SageCyclotomicField(int(4))
    i = field.gen()
    zero, one, half = field.zero(), field.one(), field(int(2)) ** int(-1)
    middle = field(int(8))
    witt = sage_matrix(field, int(3), int(3), [zero, zero, one, zero, middle, zero, one, zero, zero])
    basis = sage_matrix(field, int(3), int(3), [one, half, zero, zero, half, zero, zero, zero, field(int(2))])
    gram = basis.conjugate_transpose() * witt * basis
    lattice = HermitianLattice((one, i), gram.transpose())
    inverse = ~basis
    frame = HermitianWittFrame(lattice, inverse, sage_matrix(field, int(1), int(1), [middle]), int(1))
    units = [i ** int(k) for k in range(int(4))]
    pairs = [
        (sage_matrix(field, int(1), int(1), [a]), sage_matrix(field, int(1), int(1), [u]))
        for a in units
        for u in units
    ]
    expected = [
        pair for pair in pairs
        if ((pair[0][int(0), int(0)] - pair[1][int(0), int(0)]) * half).is_integral()
    ]
    assert sum(1 for _ in expected) == 8
    assert sum(1 for _ in frame.levi_candidates()) == 16
    assert list(frame.liftable_levi_image(pairs)) == expected
    index, _generators = frame.levi_image_schreier()
    assert index == int(2)
    assert sum(1 for _ in frame.pointwise_levi_image()) == 2
    isotropic = inverse.column(int(0))
    for generator in frame.stabilizer_generators(True):
        assert generator * isotropic == isotropic
        assert generator.conjugate_transpose() * gram * generator == gram
        assert all(entry.is_integral() for entry in generator.list())
        assert all(entry.is_integral() for entry in (~generator).list())
