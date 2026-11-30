import runpy
import sys
import time

sys.path.insert(0, "/repo/src")
sys.path.insert(0, "/work/src")
namespace = runpy.run_path("/repo/tests/lattices/test_oplus_plane_orbit_split.sage")
for name in (
    "test_the_second_ambient_plane_class_is_a_single_o_plus_orbit",
    "test_the_two_plane_classes_of_the_blind_lattice_are_three_o_plus_orbits",
    "test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits",
    "test_the_marked_stabilizer_family_decides_a_plane_without_a_parabolic_certificate",
    "test_the_exact_plane_stabilizer_family_survives_an_indefinite_quotient",
):
    started = time.monotonic()
    namespace[name]()
    print("PASSED", name, f"{time.monotonic()-started:.1f}s", flush=True)
