# Implementation plan: Compact exact arithmetic cusp rows

Authority: [#588](https://github.com/dzackgarza/sage-extensions/issues/588), source revision `f8e2136d3f28ef01fbdb2795ebbca78cd5e0587d`, issue updated 2026-12-06T11:21:53Z. The original issue retains its complete acceptance.

The current _ArithmeticCuspEngine and _arithmetic_cusp in src/sage_extensions/categories/isotropic_orbits.py already name cusps by exact ambient span and rank; _subobject_of_span builds the representative. _plane_orbit_from_parabolic_stabilizer and register_isotropic_lift in orthogonal_quotients.py own the transported row/lift; lattices.py owns the current weak-cached _lattice_subobject_spanning and _primitive_isotropic_subobject. Reuse the existing representation, exact identity and owner operations, including transport in lattice_morphisms.py.

Verify a decisive small specimen through the actual public representative and release paths of both groups. Correct actual retention or mathematical defects at their owner under a focused red regression. Reuse #584–#585 evidence; do not implement a second cusp representation. The full existing tests/coble_gamma_co_2_incidence_rows.py driver with the actual Otilde and Otilde+ labels and divided-class/auto route is the final full acceptance, not the per-edit loop.
