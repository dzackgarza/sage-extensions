"""Measure the actual public call on the two published line representatives."""
import json, os, signal, sys, time
START = time.monotonic()
def stage(m):
    print(f"[t={time.monotonic()-START:7.1f}s] {m}", flush=True)

PORTREPO = os.environ["PORTREPO"]; REPO = os.environ["REPO"]
sys.path.insert(0, PORTREPO + "/src"); sys.path.insert(0, REPO + "/src")

stage("imports")
import sage_extensions
from sage.matrix.constructor import matrix
from sage.all import ZZ
from sage_extensions.all import Lattices, ZZ as PZZ
from sage_indefinite_port.indefinite.marked_lattices import INDUCTION
stage(f"imported; sage_extensions from {sage_extensions.__file__}")

FIX = json.load(open(PORTREPO + "/tests/fixtures/unpolarized_enriques.json"))
G = FIX["lattice"]["gram"]
N = Lattices(PZZ)([[int(x) for x in row] for row in G])
stage(f"N: rank {N.rank()} sig {N.signature_pair()}")
Gm = matrix(ZZ, G)

def report(name, vec, gens):
    bad = 0; dets = set(); images = set()
    basis = tuple(N.module_generators().values())
    for g in gens:
        M = matrix(ZZ, [[int(x) for x in g(b).to_vector()] for b in basis])
        if M * Gm * M.transpose() != Gm: bad += 1
        dets.add(int(M.det()))
        w = g(N(vec))
        images.add(tuple(int(x) for x in w.to_vector()))
    print(f"{name}: {len(gens)} gens; gram-bad {bad}; dets {sorted(dets)}; "
          f"line images {sorted(images)}", flush=True)

class Cap(Exception): pass
def _alarm(sig, frame): raise Cap()
signal.signal(signal.SIGALRM, _alarm)

CAP = int(os.environ.get("CAP", "240"))
for rep in sorted(FIX["component_preserving_group"]["line_representatives"], key=lambda r: r["id"], reverse=True):
    vec = [int(x) for x in rep["basis"][0]]
    v = N(vec)
    stage(f"{rep['id']} ({rep.get('description')}): calling INDUCTION.line_automorphism_generators, cap {CAP}s")
    t0 = time.monotonic()
    signal.alarm(CAP)
    try:
        gens = tuple(INDUCTION.line_automorphism_generators(N, v))
        signal.alarm(0)
        stage(f"{rep['id']}: returned {len(gens)} gens in {time.monotonic()-t0:.1f}s")
        report(rep["id"], vec, gens)
    except Cap:
        stage(f"{rep['id']}: CAP at {time.monotonic()-t0:.1f}s, no return")
print("PROBE_DONE")
