r"""The arrow type of a fixed Mor is the one its declared graph states.

The arrow type is generated once per family and key, from the first Mor that
asks for it, so what the key holds decides every later Mor's arrows.  A Mor's
arrows are the arrows of its own declared graph: the Mor classes its declared
supercategories select from their endpoints.  So two Mors of one family whose
endpoints select different classes are different theories, and each one's type
is the same whichever Mor the session asked for first.

Sage orders the parent classes of unrelated categories by the order the session
built them, so a row that has to see an order reads a fresh process; the runner
in ``conftest.py`` reports, for each Mor, the classes whose operations its
arrows carry and whether those are ``AlgebraMor``'s.
"""

from sage_extensions.all import *  # noqa: F401,F403


def test_each_mor_keeps_its_own_arrows_in_either_order_and_with_its_diagonal_role() -> None:
    r"""Three sessions state one arrow type for each Mor: de Rham first, de Rham second, ``End_C`` first.

    **Its own arrows.**  The Mors are ``DifferentialGradedAlgebras(ZZ)``'s at
    ``Lambda(Q[1], x_0)`` and at ``Gamma(Z[x])``.  The de Rham algebra is a
    framed algebra, so the algebra Mor its declared graph holds at
    ``Algebras(ZZ).Associative().Unital()`` is ``AlgebraMor``, the class whose
    arrows are built from generator images.  ``Gamma(Z[x])`` is not framed, so
    the algebra Mor there is the multiplicative one, whose arrows preserve
    multiplication and the unit and are not built from generator images.  Both
    algebras are objects of one category, so both Mors are Mors of one family,
    and a key that omitted the endpoints' selection gave whichever was built
    first the other's arrows.

    **In either order.**  The sessions agree Mor by Mor, not each with
    whichever Mor it built first.  So do ``Modules(ZZ).Mor(Gamma(Z[x]))`` and
    ``AugmentedAlgebras(ZZ).Mor(Gamma(Z[x]))``: an augmented algebra is an
    algebra and a module, so these are two Mors over one object with two
    declared graphs, and each keeps the arrows of its own graph.

    **With its diagonal role.**  Asking for ``End_C(X)`` attaches the diagonal
    role to the interned ``Mor_C(X, X)`` and adds that role's diagonal
    supercategories to the Mor's declared graph, so a session that asked for
    the endomorphisms first generates each algebra's arrow type under a key
    holding the role.  The role supplies no arrow operation of its own.
    """
    de_rham_first = arrow_type_run(de_rham_first=True, role_attached=False)
    divided_power_first = arrow_type_run(de_rham_first=False, role_attached=False)
    with_role = arrow_type_run(de_rham_first=True, role_attached=True)

    assert de_rham_first.returncode == 0, de_rham_first.stderr
    assert divided_power_first.returncode == 0, divided_power_first.stderr
    assert with_role.returncode == 0, with_role.stderr
    for run in (de_rham_first, divided_power_first):
        assert run.algebra_morphism_arrows["de_rham"] is True
        assert run.algebra_morphism_arrows["divided_power"] is False
    for mor in ("de_rham", "divided_power", "module", "slice"):
        assert de_rham_first.arrow_types[mor] == divided_power_first.arrow_types[mor]
    for mor in ("de_rham", "divided_power"):
        assert with_role.arrow_types[mor] == de_rham_first.arrow_types[mor]


def test_the_diagonal_family_selects_one_mor_class_from_both_endpoints() -> None:
    r"""``End_C`` selects the same Mor class at the two algebras whose Mors differ.

    The two differential graded algebras above are objects of one category
    whose Mors there are different classes -- ``AlgebraMor`` for the framed de
    Rham algebra, the multiplicative class for ``Gamma(Z[x])`` -- and the
    diagonal family still answers with one class for both endpoints.  A
    diagonal entry in an arrow-type key would therefore be that same entry at
    every endpoint, which is why the role itself, and not the class its family
    selects, is the input to the key.
    """
    differential_graded = DifferentialGradedAlgebras(ZZ)
    de_rham = DeRhamAlgebras(ZZ).an_object()
    gamma = DividedPowerAlgebras(ZZ)(ZZ.free_module(("x",)))
    divided = differential_graded(gamma, lambda element: gamma.zero())
    ends = differential_graded.category_packet().Ends()

    assert ends.fixed_category_class_for(
        de_rham, de_rham
    ) is ends.fixed_category_class_for(divided, divided)
