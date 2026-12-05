r"""Certify a bounded public slice of one Coble kernel incidence row.

Unlike the #585 probe, this includes the seed plane, so each plane contributes
three incident line classes and N planes produce 3N distinct endpoint records.
The probe checks every sliced representative and span, finite-image separation
of every line cusp, exact divided-class labels, and zero retained lifts on exit.
It retains every cusp and incidence record through the final identity checks.
"""

import argparse
import json
import os
import time
from itertools import islice

from sage_extensions.all import *
from sage_extensions.categories.orthogonal_quotients import _isotropic_line_image_key

parser = argparse.ArgumentParser()
parser.add_argument("--group", choices=("Otilde", "Otilde+"), required=True)
parser.add_argument("--planes", type=int, default=1000)
args = parser.parse_args()
started = time.monotonic()
MEMORY_LIMIT_MIB = 2560


def memory_mib(field):
    with open(f"/proc/{os.getpid()}/status") as handle:
        for line in handle:
            if line.startswith(field):
                return int(line.split()[1]) / 1024
    raise AssertionError(f"{field} is unavailable")


def rss_mib():
    return memory_mib("VmRSS:")


def high_water_mib():
    return memory_mib("VmHWM:")


lattice = NamedLattices.Tco
stable = lattice.stable_orthogonal_group()
subgroup = stable if args.group == "Otilde" else lattice.stable_positive_orthogonal_group()
quotient = subgroup.finite_character_quotient()
print(json.dumps({"event": "start", "group": args.group, "planes": args.planes, "rss_mib": rss_mib()}), flush=True)
line_cusps = tuple(subgroup.cusps(1))
line_keys = {cusp.span(): _isotropic_line_image_key(quotient, cusp.representative()) for cusp in line_cusps}
assert len(set(line_keys.values())) == len(line_cusps)
print(json.dumps({"event": "line-row", "count": len(line_cusps), "distinct_finite_keys": len(set(line_keys.values())), "seconds": time.monotonic() - started, "rss_mib": rss_mib()}), flush=True)

walk = subgroup.divided_class_incidence_of_planes(islice(iter(subgroup.cusps(2)), args.planes))
plane_spans = set()
retained_cusps = list(line_cusps)
retained_edges = []
endpoint_records = set()
endpoint_keys = set()
line_degrees = {}
plane_degrees = {}
primitive = 0
positions = 0
for position, (cusp, entries) in enumerate(walk, start=1):
    span = cusp.span()
    assert span not in plane_spans, position
    plane_spans.add(span)
    assert int(cusp.module_rank()) == 2
    plane = cusp.representative()
    assert plane.module_rank() == 2
    assert plane.is_primitive() is True
    assert plane.is_totally_isotropic() is True
    assert plane.gram_tensor() == plane.gram_tensor().parent().zero()
    primitive += 1
    del plane
    positions = position
    retained_cusps.append(cusp)
    retained_edges.extend(entries)
    assert len(entries) == 3, (position, len(entries))
    for entry in entries:
        assert entry.plane_cusp() is cusp
        assert entry.divided_classes() == line_keys[entry.line_cusp().span()]
        endpoint = (id(entry.line_cusp()), id(cusp))
        assert endpoint not in endpoint_records, position
        endpoint_records.add(endpoint)
        endpoint_keys.add((entry.line_cusp().span(), span))
        line_degrees[entry.line_cusp().span()] = line_degrees.get(entry.line_cusp().span(), 0) + 1
        plane_degrees[span] = plane_degrees.get(span, 0) + 1
    retained = int(quotient.retained_isotropic_lift_count())
    if position <= 10 or position % 100 == 0:
        print(json.dumps({"event": "checkpoint", "position": position, "primitive": primitive, "edges": len(endpoint_records), "retained_lifts": retained, "seconds": time.monotonic() - started, "rss_mib": rss_mib()}), flush=True)

assert positions == args.planes
assert primitive == args.planes
assert len(retained_edges) == 3 * args.planes
assert len({id(cusp) for cusp in retained_cusps}) == len(retained_cusps)
assert len(endpoint_records) == 3 * args.planes
assert len(endpoint_keys) == 3 * args.planes
assert set(plane_degrees.values()) == {3}
assert len(plane_degrees) == args.planes
retained = int(quotient.retained_isotropic_lift_count())
assert retained == 0, retained
high_water = high_water_mib()
print(json.dumps({"event": "result", "group": args.group, "planes": positions, "primitive_planes": primitive, "distinct_plane_spans": len(plane_spans), "edges": len(endpoint_records), "distinct_endpoint_keys": len(endpoint_keys), "line_vertices": len(line_degrees), "plane_degree_values": sorted(set(plane_degrees.values())), "line_degree_min": min(line_degrees.values()), "line_degree_max": max(line_degrees.values()), "retained_lifts": retained, "seconds": time.monotonic() - started, "rss_mib": rss_mib(), "high_water_mib": high_water}), flush=True)
assert high_water < MEMORY_LIMIT_MIB, high_water
