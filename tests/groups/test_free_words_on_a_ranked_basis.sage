r"""Free-word evaluation retains the selected finite basis and multiplication order."""

import pytest

from sage_extensions.all import *


def test_a_finite_named_free_basis_keeps_its_word_images_and_inverses():
    labels = Sets()(('z', 'a', 'm'))
    source = Groups.Free(index_set=labels)
    z = source.free_generator('z')
    a = source.free_generator('a')
    m = source.free_generator('m')
    target_labels = Sets()(('p', 'q', 'r'))
    target = Groups.Free(index_set=target_labels)
    p = target.free_generator('p')
    q = target.free_generator('q')
    r = target.free_generator('r')
    morphism = source.Mor(target)({'z': q, 'a': ~p, 'm': r})
    word = z * a**2 * ~m * ~z
    assert source.free_basis() is labels
    assert morphism(word) == q * (~p)**2 * ~r * ~q
    assert morphism(~word) * morphism(word) == target.one()
    assert morphism(z * ~z) == target.one()


def test_generator_keyed_dictionary_defines_the_same_basis_map():
    labels = Sets()(("left", "right"))
    source = Groups.Free(index_set=labels)
    a, b = source.free_generator("left"), source.free_generator("right")
    target = Groups.S(3)
    x, y = target((1, 2)), target((1, 2, 3))
    by_label = source.Mor(target)({"left": x, "right": y})
    by_letter = source.Mor(target)({a: x, b: y})

    assert by_letter.generator_morphism().domain() is labels
    assert by_letter(a * ~b * a) == by_label(a * ~b * a) == x * ~y * x
    assert by_letter.image().order() == 6
    with pytest.raises(AssertionError):
        source.Mor(target)({a: x})
    with pytest.raises(AssertionError):
        source.Mor(target)({"left": x, b: y})
