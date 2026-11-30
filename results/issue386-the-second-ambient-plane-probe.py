import sys
import time

sys.path.insert(0, "/repo/src")
sys.path.insert(0, "/work/src")

from sage.libs.gap.libgap import libgap
from sage_extensions.all import Lattices, ZZ
from sage_extensions.categories.isotropic_orbits import _divided_discriminant_classes
from sage_extensions.categories.orthogonal_quotients import _plane_orbit_from_odd_stabilizer

STARTED = time.monotonic()


def stamp(label):
    print(f"[{time.monotonic() - STARTED:8.3f}s] {label}", flush=True)


GRAM = [[0, 0, 3, 0], [0, 0, 0, 9], [3, 0, -6, -5], [0, 9, -5, -6]]
lattice = Lattices(ZZ)(GRAM)
basis = tuple(lattice.module_generators())
vectors = {
    "P": (basis[0], basis[1]),
    "Q": (basis[0] + 2 * basis[1], 9 * basis[1] - 6 * basis[2] + basis[3]),
}
planes = {
    name: lattice.primitive_isotropic_subobject(*terms) for name, terms in vectors.items()
}
group = lattice.O_plus()
automorphisms = lattice.Aut()
quotient = group.finite_character_quotient()
spinor = quotient._real_spinor_norm
zero = lattice.base_ring().zero()

print("lattice", lattice, "rank", int(lattice.module_rank()))
print("quotient index of chi(O+) in chi(O(L))",
      int(libgap.Index(quotient._gap_image(), quotient._gap_subgroup())))
print("spinor kernel", quotient.spinor_kernel,
      "determinant kernel", quotient.determinant_kernel,
      "discriminant factor", quotient._has_discriminant)
stamp("quotient")

for name, terms in vectors.items():
    plane = planes[name]
    coordinates = [[int(entry) for entry in term.to_vector()] for term in terms]
    minors = [
        coordinates[0][i] * coordinates[1][j] - coordinates[0][j] * coordinates[1][i]
        for i in range(4)
        for j in range(i + 1, 4)
    ]
    greatest = 0
    for minor in minors:
        greatest = max(greatest, abs(minor))
    print(f"{name} q values", [term.q() == zero for term in terms],
          "cross pairing", lattice.b(terms[0], terms[1]) == zero)
    print(f"{name} coordinates", coordinates, "2x2 minors", minors,
          "largest", greatest)
    print(f"{name} primitive", plane.is_primitive(), "rank", int(plane.module_rank()),
          "perp rank", int(plane.into_perpendicular().codomain().module_rank()),
          "quotient rank", int(plane.isotropic_quotient().module_rank()))
    print(f"{name} divided classes",
          tuple(map(str, _divided_discriminant_classes(lattice, plane))))
stamp("plane structure")

for name, plane in planes.items():
    decision = plane.parabolic_completeness_decision()
    witness = quotient.plane_odd_character_witness(plane)
    print(f"{name} parabolic_completeness_decision", decision)
    print(f"{name} plane_odd_character_witness",
          "None" if witness is None else
          {"integral": witness in automorphisms,
           "stabilizes (both directions)": plane.stabilizes(witness) is True,
           "determinant": int(witness.determinant()),
           "real spinor norm one": bool(spinor(witness).is_one()),
           "in O+": witness in group})
    print(f"{name} direct _plane_orbit_from_odd_stabilizer",
          len(_plane_orbit_from_odd_stabilizer(group, plane) or ()))
    stamp(f"{name} witness and decision")

for name, plane in planes.items():
    marked = tuple(automorphisms.isotropic_stabilizer_generators(plane))
    exact = tuple(quotient.exact_isotropic_stabilizer_generators(plane))
    parabolic = tuple(plane.parabolic_stabilizer_generators())
    print(f"{name} certified family", len(parabolic),
          "marked family", len(marked), "exact family", len(exact),
          "parabolic == exact", parabolic == exact)
    for label, family in (("certified", parabolic), ("marked", marked)):
        rows = [
            (int(generator.determinant()), bool(spinor(generator).is_one()),
             generator in group, plane.stabilizes(generator) is True)
            for generator in family
        ]
        print(f"{name} {label} (det, real sn one, in O+, stabilizes)", rows)
        print(f"{name} {label} outside O+", sum(1 for row in rows if not row[2]),
              "all determinants one", all(row[0] == 1 for row in rows))
        stamp(f"{name} {label} parity")

    def character_image(family):
        return libgap.Subgroup(
            quotient._gap_image(),
            [quotient._gap_of_key(quotient.image(generator)) for generator in family],
        )

    chi_marked = character_image(marked)
    chi_exact = character_image(exact)
    print(f"{name} |chi(marked)|", libgap.Size(chi_marked),
          "|chi(exact)|", libgap.Size(chi_exact),
          "chi(marked) <= chi(exact)", bool(libgap.IsSubgroup(chi_marked, chi_exact)),
          "chi(exact) <= chi(marked)", bool(libgap.IsSubgroup(chi_exact, chi_marked)))
    subgroup_image = quotient._gap_subgroup()
    print(f"{name} marked images inside chi(O+)",
          [bool(quotient._gap_of_key(quotient.image(generator)) in subgroup_image)
           for generator in marked])
    print(f"{name} splittings from certified", len(quotient.splitting_isometries(parabolic)),
          "from marked", len(quotient.splitting_isometries(marked)),
          "from exact", len(quotient.splitting_isometries(exact)))
    stamp(f"{name} character image and splittings")

for label, named in (("Q", [planes["Q"]]), ("P", [planes["P"]]),
                     ("P+Q", [planes["P"], planes["Q"]])):
    orbits = group.isotropic_plane_orbits(named)
    representatives = tuple(orbit.representative() for orbit in orbits)
    print(f"public isotropic_plane_orbits({label})", int(orbits.cardinality()),
          "primitive", [representative.is_primitive() for representative in representatives],
          "ambient class of each",
          [[source for source in ("P", "Q")
            if automorphisms.isotropic_equivalence_witness(planes[source], representative)
            in automorphisms] for representative in representatives])
    print(f"public isotropic_plane_orbits({label}) pairwise O+ witnesses",
          [(i, j, group.isotropic_equivalence_witness(representatives[i], representatives[j])
            in group) for i in range(len(representatives))
           for j in range(i + 1, len(representatives))])
    stamp(f"public row {label}")
