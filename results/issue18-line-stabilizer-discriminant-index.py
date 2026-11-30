"""The published discriminant index, read off the family the public call returns."""
import json, os, sys, time
START = time.monotonic()
def stage(m): print(f"[t={time.monotonic()-START:7.1f}s] {m}", flush=True)
PORTREPO = os.environ["PORTREPO"]; REPO = os.environ["REPO"]
sys.path.insert(0, PORTREPO + "/src"); sys.path.insert(0, REPO + "/src")
from sage_extensions.all import Lattices, ZZ as PZZ
from sage_indefinite_port.indefinite.marked_lattices import INDUCTION
FIX = json.load(open(PORTREPO + "/tests/fixtures/unpolarized_enriques.json"))
N = Lattices(PZZ)([[int(x) for x in row] for row in FIX["lattice"]["gram"]])
target = N.discriminant_group().orthogonal_group()
whole = int(target.cardinality())
stage(f"|O(q_N)| = {whole}")
for rep in sorted(FIX["component_preserving_group"]["line_representatives"], key=lambda r: r["id"]):
    v = N([int(x) for x in rep["basis"][0]])
    t0 = time.monotonic()
    gens = tuple(INDUCTION.line_automorphism_generators(N, v))
    stage(f"{rep['id']}: {len(gens)} gens in {time.monotonic()-t0:.1f}s")
    t0 = time.monotonic()
    image = target.subgroup_on(tuple(g.discriminant_morphism() for g in gens))
    order = int(image.cardinality())
    stage(f"{rep['id']}: image order {order} in {time.monotonic()-t0:.1f}s; "
          f"index {whole // order} (published {rep['discriminant_stabilizer_index']})")
print("PROBE2_DONE")
