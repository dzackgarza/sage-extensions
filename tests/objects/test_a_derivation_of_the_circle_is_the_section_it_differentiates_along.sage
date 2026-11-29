r"""On the two-chart circle, a derivation of $C^\infty(S^1)$ is the section it differentiates along.

$\Gamma(TM) \to \operatorname{Der} C^\infty(M)$, $V \mapsto (f \mapsto Vf)$, is an isomorphism
(Lee, *Introduction to Smooth Manifolds*, 2nd ed., Prop. 8.15).  The section is read on the
functions $H_N x$ and $H_S y$, $H$ the bumps of the two stereographic charts (Lee,
Lemma 2.22 and Prop. 2.25): $H_N = 1$ on $|x| < 2$ and $H_S = 1$ on $|y| < 2$, and these
balls cover $S^1$, so in each chart some $d(H x)$ is $dx$ and the Jacobian has rank one.

The specimen is the frame $E$ with $E_N = (1+x^2)\partial_x$, $E_S = -(1+y^2)\partial_y$
(these agree, since $\partial_x = -y^2 \partial_y$ under $y = 1/x$), and the derivation
$f \mapsto E(f)$: the recovered section has the components $1 + x^2$ and $-(1 + y^2)$, so
$5$ at $x = 2$ and $-5/4$ at $y = 1/2$.
"""

from sage_extensions.all import *


def _the_circle_and_its_frame(name=None):
    r"""$S^1$, its sections, and the frame $E$ stated on both stereographic charts."""
    circle = SmoothManifolds().sphere(1, name=name)
    north = circle.atlas()["U_N"]
    south = circle.atlas()["U_S"]
    sections = circle.tangent_bundle().sections()
    frame = sections.section(
        {
            "U_N": (north.function_ring().one() + north.coordinate(0) ** 2,),
            "U_S": (-(south.function_ring().one() + south.coordinate(0) ** 2),),
        }
    )
    return circle, north, south, sections, frame


def test_the_derivation_along_the_frame_of_the_circle_gives_back_the_frame() -> None:
    r"""$f \mapsto E(f)$ is read back as $E$: $1 + x^2$ on $U_N$ and $-(1 + y^2)$ on $U_S$."""
    _circle, north, south, sections, frame = _the_circle_and_its_frame()

    recovered = sections.from_derivation(lambda function: frame(function))

    assert recovered.parent() is sections
    assert recovered.components()["U_N"][0](north.domain()((2,))) == RR(5)
    assert recovered.components()["U_S"][0](south.domain()((RR(1) / RR(2),))) == RR(-5) / RR(4)
    assert recovered == frame


def test_a_derivation_that_is_twice_the_frame_is_read_as_twice_the_frame() -> None:
    r"""$f \mapsto 2E(f)$ is the section $2E$: $2(1 + x^2)$, which is $10$ at $x = 2$."""
    _circle, north, _south, sections, frame = _the_circle_and_its_frame()

    recovered = sections.from_derivation(lambda function: frame(function) + frame(function))

    assert recovered.components()["U_N"][0](north.domain()((2,))) == RR(10)
    assert recovered == frame + frame


def test_the_bracket_of_two_sections_is_read_as_the_section_it_is() -> None:
    r"""$D f = E(gEf) - gE(Ef)$ is a derivation not presented as a section; it is the section $E(g)E$.

    $[E, gE] = E(g)E$ (Lee, *Introduction to Smooth Manifolds*, 2nd ed., Prop. 8.28 (d)
    reads $[X, gY] = g[X,Y] + (Xg)Y$, with $[E, E] = 0$).  With $g = u_1 = 2x/(1+x^2)$,
    $E(g) = 2(1-x^2)/(1+x^2)$ on $U_N$, so the component is $2(1-x^2)$: $-6$ at $x = 2$.
    On $U_S$ it is $2(1-y^2)$, $3/2$ at $y = 1/2$, which is $-6 \cdot (-y^2)$ at $y = 1/2$.
    """
    circle, north, south, sections, frame = _the_circle_and_its_frame()
    x = north.coordinate(0)
    y = south.coordinate(0)
    g = circle.smooth_function(
        {
            "U_N": north.section_ratio(2 * x, north.function_ring().one() + x**2),
            "U_S": south.section_ratio(2 * y, south.function_ring().one() + y**2),
        }
    )
    scaled = g * frame

    recovered = sections.from_derivation(
        lambda function: frame(scaled(function)) - g * frame(frame(function))
    )

    assert recovered.components()["U_N"][0](north.domain()((2,))) == RR(-6)
    assert recovered.components()["U_S"][0](south.domain()((RR(1) / RR(2),))) == RR(3) / RR(2)


def test_recovering_a_derivation_at_a_cauchy_presented_circle_point() -> None:
    r"""On the north chart, 2(1+x^2) d/dx has coefficient 52 at x=5.

    The scalar factor is a retained smooth germ, not a symbolic formula;
    the inverse must use locality rather than assume a global coordinate
    expression for every value of the derivation.
    """
    circle = SmoothManifolds().sphere(1)
    north, south = circle.atlas()["U_N"], circle.atlas()["U_S"]
    sections = circle.tangent_bundle().sections()
    frame = sections.section({
        "U_N": (north.function_ring().one()+north.coordinate(0)**2,),
        "U_S": (-(south.function_ring().one()+south.coordinate(0)**2),),
    })
    scalar = circle.smooth_functions().from_local_derivatives(
        lambda chart, point, alpha: RR(0) if any(alpha) else RR(2))
    field = sections.trivialized_by(frame).trivialization().forward(scalar)
    recovered = sections.from_derivation(lambda f: field(f))
    a = RR.of_cauchy(Sets().Mor(NN,QQ)(lambda n: QQ(5)+QQ(1)/QQ(2)**int(n)))
    point = circle.point((a,),"U_N")
    value = recovered.components()["U_N"][0](north.domain()(point))
    assert recovered.parent() is sections
    assert value.parent() is RR
    assert ask(value>RR(51)) is True and ask(value<RR(53)) is True


def test_derivation_on_a_cut_chart_reads_global_extension_at_an_excluded_point():
    r"""Local coordinate recovery uses a genuine global smooth function."""
    circle, north, south, sections, frame = _the_circle_and_its_frame()
    scalar = circle.smooth_functions().from_local_derivatives(
        lambda chart, point, alpha: RR(0) if any(alpha) else RR(2))
    field = sections.trivialized_by(frame).trivialization().forward(scalar)
    circle.chart_on_open_subset("V", "x1", "U_N", (north.coordinate(0),),
                                same_coordinates=True)
    pole = circle.point((0,), "U_S")

    def derivation(f):
        assert f(pole).parent() is RR
        return field(f)

    recovered = sections.from_derivation(derivation)
    point = circle.point((2,), "V")
    assert tuple(recovered.components_at(point, "V")) == (RR(10),)


def test_derivation_reads_global_extension_at_a_cauchy_presented_pole():
    r"""A Cauchy name of zero must not require deciding exact equality to zero."""
    circle, north, south, sections, frame = _the_circle_and_its_frame()
    algebra = circle.smooth_functions()
    scalar = algebra.from_local_derivatives(
        lambda chart, point, alpha: RR(0) if any(alpha) else RR(2))
    field = sections.trivialized_by(frame).trivialization().forward(scalar)
    zero = RR.of_cauchy(Sets().Mor(NN, QQ)(lambda n: QQ(1)/QQ(2)**int(n)))
    pole = circle.point((zero,), "U_S")
    observed = []

    def derivation(f):
        result = field(f)
        observed.append((f(pole), result(pole)))
        return result

    recovered = sections.from_derivation(derivation)
    assert tuple(recovered.components_at(circle.point((2,), "U_N"))) == (RR(10),)
    assert observed
    assert observed[-1] == (RR.zero(), RR.zero())

def test_effective_separation_for_a_new_coordinate_presentation():
    r"""The affine coordinate w=x+1 has the same circle topology as x.

    The separated-box certificate is computed from the stereographic
    embedding on the new chart, not from membership or a known bump value.
    """
    circle, north, south, sections, frame = _the_circle_and_its_frame()
    algebra = circle.smooth_functions()
    scalar = algebra.from_local_derivatives(
        lambda chart, point, alpha: RR(0) if any(alpha) else RR(2))
    field = sections.trivialized_by(frame).trivialization().forward(scalar)
    shifted = circle.chart_on_open_subset("shifted", "w", "U_N",
                                        (north.function_ring().one(),))
    circle.transition_map("shifted", "U_N",
                          (shifted.coordinate(0)-shifted.function_ring().one(),),
                          (north.coordinate(0)+north.function_ring().one(),))
    def image_box(chart, box):
        lo, hi = box[0]
        if chart.label() == "shifted":
            lo, hi = lo-QQ.one(), hi-QQ.one()
        lower = QQ.zero() if lo <= 0 <= hi else min(lo**2, hi**2)
        upper = max(lo**2, hi**2)
        xs = tuple(2*t/(1+q) for t in (lo, hi) for q in (lower, upper))
        sign = -1 if chart.label() == "U_S" else 1
        zs = tuple(sign*(1-2/(1+q)) for q in (lower, upper))
        return ((min(xs), max(xs)), (min(zs), max(zs)))
    def separate(left, a, right, b, effort):
        return any(hi < lo2 or hi2 < lo for (lo, hi), (lo2, hi2)
                   in zip(image_box(left, a), image_box(right, b), strict=True))
    circle.declare_chart_box_separation(separate, on_charts=lambda a,b:
                                       {a.label(), b.label()} == {"shifted", "U_S"})
    zero = RR.of_cauchy(Sets().Mor(NN, QQ)(lambda n: QQ(1)/QQ(2)**int(n)))
    pole = circle.point((zero,), "U_S")
    overlap = circle.point((RR(1)/RR(2),), "U_S")
    observed = []
    def derivation(f):
        result = field(f)
        observed.append((f(pole), result(pole), f(overlap), result(overlap)))
        return result
    recovered = sections.from_derivation(derivation)
    point = circle.point((3,), "shifted")
    assert tuple(recovered.components_at(point)) == (RR(10),)
    assert observed[-1] == (RR(0), RR(0), RR(3), RR(10))

    restricted = circle.chart_on_open_subset("shifted_restricted", "w", "shifted",
                                            (shifted.function_ring().one(),),
                                            same_coordinates=True)
    point = circle.point((3,), restricted.label())
    assert tuple(recovered.components_at(point)) == (RR(10),)
    assert observed[-1] == (RR(0), RR(0), RR(3), RR(10))


def test_derivation_reads_extension_between_restrictions_of_the_same_coordinates():
    r"""A translated circle chart separates its own restricted coordinates.

    In w=x+1, V={w != 0} and W={w != 1} inherit the same injective
    coordinate map. A bump centered at w=3 with closed radius at most 1
    vanishes near w=0, without deciding whether a Cauchy name equals zero
    and without an embedding or a separately registered separator.
    """
    circle, north, south, sections, frame = _the_circle_and_its_frame("Circle with sibling chart restrictions")
    algebra = circle.smooth_functions()
    scalar = algebra.from_local_derivatives(
        lambda chart, point, alpha: RR(0) if any(alpha) else RR(2))
    field = sections.trivialized_by(frame).trivialization().forward(scalar)
    shifted = circle.chart_on_open_subset("shifted", "w", "U_N",
                                        (north.function_ring().one(),))
    circle.transition_map("shifted", "U_N",
                          (shifted.coordinate(0)-shifted.function_ring().one(),),
                          (north.coordinate(0)+north.function_ring().one(),))
    w = shifted.coordinate(0)
    v = circle.chart_on_open_subset("V", "v", "shifted", (w,),
                                    same_coordinates=True)
    circle.chart_on_open_subset("W", "z", "shifted",
                                (w-shifted.function_ring().one(),),
                                same_coordinates=True)
    zero = RR.of_cauchy(Sets().Mor(NN, QQ)(lambda n: QQ(1)/QQ(2)**int(n)))
    exterior = circle.point((zero,), "W")
    observed = []

    def derivation(f):
        result = field(f)
        observed.append((f(exterior), result(exterior)))
        return result

    recovered = sections.from_derivation(derivation)
    assert tuple(recovered.components_at(circle.point((3,), v.label()))) == (RR(10),)
    assert observed[-1] == (RR(0), RR(0))


def test_coordinate_change_transports_the_atlas_separation_certificate():
    r"""Use the existing circle topology in a different smooth coordinate.

    The chart w=2x+1 has the north chart's entire domain. A bump centered
    at w=5 agrees with w near x=2, and vanishes near the south pole.
    Its derivative along twice the standard frame is 20 at the center
    and zero at the pole. No separate pair certificate should be needed:
    the actual coordinate change carries w-boxes to x-boxes.
    """
    circle, north, south, sections, frame = _the_circle_and_its_frame(
        "Circle with a reparameterized north chart")
    scalar = circle.smooth_functions().from_local_derivatives(
        lambda chart, point, alpha: RR.zero() if any(alpha) else RR(2))
    field = sections.trivialized_by(frame).trivialization().forward(scalar)
    shifted = circle.chart_on_open_subset("affine", "w", "U_N",
                                         (north.function_ring().one(),))
    one = shifted.function_ring().one()
    w = shifted.coordinate(0)
    x = north.coordinate(0)
    circle.transition_map("affine", "U_N",
                          ((RR(1)/RR(2))*(w-one),),
                          (2*x+north.function_ring().one(),))
    zero = RR.of_cauchy(Sets().Mor(NN, QQ)(
        lambda n: QQ(1)/QQ(2)**int(n)))
    pole = circle.point((zero,), "U_S")
    observed = []

    def derivation(f):
        result = field(f)
        observed.append((f(pole), result(pole)))
        return result

    recovered = sections.from_derivation(derivation)
    point = circle.point((5,), "affine")
    assert tuple(recovered.components_at(point)) == (RR(20),)
    assert observed[-1] == (RR.zero(), RR.zero())

def test_separation_transports_through_composed_rational_coordinate_changes():
    r"""For w=2x+1, z=1/w on w!=0, the derivative at x=2 is -4/5.

    The z-chart is a proper open subchart of the w-chart. The latter is
    the whole north domain in new coordinates. The original circle
    separation datum must therefore separate the south pole from the
    support of the z-coordinate bump, using both coordinate changes.
    """
    circle, north, south, sections, frame = _the_circle_and_its_frame(
        "Circle with a composed rational chart")
    scalar = circle.smooth_functions().from_local_derivatives(
        lambda chart, point, alpha: RR.zero() if any(alpha) else RR(2))
    field = sections.trivialized_by(frame).trivialization().forward(scalar)
    shifted = circle.chart_on_open_subset("affine", "w", "U_N",
                                         (north.function_ring().one(),))
    one = shifted.function_ring().one()
    w = shifted.coordinate(0)
    circle.transition_map("affine", "U_N", ((RR(1)/RR(2))*(w-one),),
                          (2*north.coordinate(0)+north.function_ring().one(),))
    reciprocal = circle.chart_on_open_subset("reciprocal", "z", "affine", (w,))
    z = reciprocal.coordinate(0)
    circle.transition_map("reciprocal", "affine",
                          (reciprocal.section_ratio(reciprocal.function_ring().one(), z),),
                          (shifted.section_ratio(one, w),),
                          source_overlap=(z,), target_overlap=(w,))
    zero = RR.of_cauchy(Sets().Mor(NN, QQ)(lambda n: QQ(1)/QQ(2)**int(n)))
    pole = circle.point((zero,), "U_S")
    observed = []

    def derivation(f):
        result = field(f)
        observed.append((f(pole), result(pole)))
        return result

    recovered = sections.from_derivation(derivation)
    point = circle.point((RR(1)/RR(5),), "reciprocal")
    assert tuple(recovered.components_at(point)) == (-RR(4)/RR(5),)
    assert observed[-1] == (RR.zero(), RR.zero())
