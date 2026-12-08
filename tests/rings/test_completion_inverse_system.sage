r"""Completion is the represented inverse limit, not a selected finite stage."""

from sage_extensions.all import *


def test_power_series_constructor_retains_the_same_adic_completion_data() -> None:
    series = QQ.power_series_ring("t")
    assert series in AdicallyCompleteRings()
    source = series.completion_source()
    t = source.algebra_generator("t")
    assert series.completion_ideal().ring() is source
    assert series.ideal_of_definition().ring() is series
    assert series.completion_map().domain() is source
    assert series.completion_map().codomain() is series
    assert series.adic_projection(3)(series.completion_map()(t**3)) == series.adic_truncation(3).zero()
    assert series.adic_projection(4)(series.completion_map()(t**3)) != series.adic_truncation(4).zero()


def test_integer_completion_at_two_retains_its_canonical_quotient_projections() -> None:
    r"""The completion of ZZ at (2) projects to ZZ/(2^n) compatibly with reduction."""
    ideal = ZZ.ideal(2)
    completion = ZZ.adic_completion(ideal)
    assert completion in AdicallyCompleteRings()
    assert completion.completion_source() is ZZ
    assert completion.completion_ideal() == ideal
    inclusion = completion.completion_map()
    assert inclusion.domain() is ZZ
    assert inclusion.codomain() is completion
    assert inclusion(ZZ.one()) == completion.one()

    two = ZZ(2)
    image = inclusion(two)
    mod_two = completion.adic_truncation(1)
    mod_four = completion.adic_truncation(2)
    for exponent, quotient in ((1, mod_two), (2, mod_four)):
        assert quotient.quotient_source() is ZZ
        assert quotient.defining_ideal() == ZZ.ideal(two**exponent)
        projection = completion.adic_projection(exponent)
        assert projection.domain() is completion
        assert projection.codomain() is quotient
        assert projection(image) == quotient.quotient_map()(two)
    assert completion.adic_projection(1)(image) == mod_two.zero()
    assert completion.adic_projection(2)(image) != mod_four.zero()
    transition = completion.adic_transition_map(2, 1)
    assert transition(completion.adic_projection(2)(image)) == completion.adic_projection(1)(image)
