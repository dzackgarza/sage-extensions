r"""Measure release of spent carried transports after a checked bounded relation."""

import argparse
import collections
import gc
import hashlib
import json
import os
import sys
import time
import traceback
import weakref
from itertools import islice
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))

from coble_gamma_co_2_incidence_rows import RowStatus, cusp_positions, row_contract
from coble_kernel_plane_rows import _plane_contract_violation

from sage_extensions.all import *
from sage_extensions.categories.orthogonal_quotients import _isotropic_line_image_key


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


def endpoint_digest(lines, planes, incidences):
    line_position = cusp_positions(lines)
    plane_position = cusp_positions(planes)
    digest = hashlib.sha256()
    for incidence in incidences:
        line = line_position(incidence.line_cusp())
        plane = plane_position(incidence.plane_cusp())
        assert line is not None and plane is not None
        digest.update(f"{line}:{plane}\n".encode("ascii"))
    return digest.hexdigest()


def survivor_report(references):
    counts = {}
    for role, role_references in references.items():
        live = [obj for ref in role_references if (obj := ref()) is not None]
        counts[role] = {
            "references": len(live),
            "distinct_objects": len({id(obj) for obj in live}),
        }
        for obj in live[:3]:
            referrers = [
                {
                    "type": f"{type(referrer).__module__}.{type(referrer).__name__}",
                    "repr": repr(referrer)[:600],
                }
                for referrer in gc.get_referrers(obj)
            ]
            print(json.dumps({
                "event": "retained-owner",
                "role": role,
                "type": f"{type(obj).__module__}.{type(obj).__name__}",
                "referrers": referrers,
                "traceback": traceback.format_stack(),
            }), flush=True)
    return counts


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--planes", type=int, default=10000)
    parser.add_argument("--release-after-relation", action="store_true")
    parser.add_argument("--baseline-high-water-mib", type=float)
    arguments = parser.parse_args(argv)
    assert arguments.planes == 10000
    started = time.monotonic()

    lattice = NamedLattices.Tco
    subgroup = lattice.stable_orthogonal_group()
    quotient = subgroup.finite_character_quotient()
    lines = tuple(subgroup.cusps(1))
    finite_keys = {
        cusp.span(): _isotropic_line_image_key(quotient, cusp.representative())
        for cusp in lines
    }
    assert len(set(finite_keys.values())) == len(lines) == 527

    planes = tuple(islice(iter(subgroup.cusps(2)), arguments.planes))
    assert len({cusp.span() for cusp in planes}) == arguments.planes
    incidences = tuple(
        incidence
        for _cusp, entries in subgroup.divided_class_incidence_of_planes(planes)
        for incidence in entries
    )
    related_lines = tuple(
        {
            id(incidence.line_cusp()): incidence.line_cusp()
            for incidence in incidences
        }.values()
    )
    outcome = row_contract(
        lattice, subgroup, "10000-before-release", related_lines, planes, incidences, "divided-class"
    )
    print(outcome.report(), flush=True)
    assert outcome.status is RowStatus.DECIDED
    assert outcome.counts == (3 * arguments.planes, len(related_lines), arguments.planes)
    before_digest = endpoint_digest(lines, planes, incidences)

    references = {"subobject": [], "source": [], "transport": []}
    owner_types = collections.Counter()
    registry = quotient._transported_isotropic_objects
    assert registry, "the bounded relation produced no carried transport records"
    for datum in registry.values():
        owner_types[f"{type(datum).__module__}.{type(datum).__name__}"] += 1
        for role in references:
            references[role].append(weakref.ref(getattr(datum, role)()))
    del datum
    gc.collect()
    before = {
        "transport_records": int(quotient.retained_isotropic_transport_count()),
        "rss_mib": rss_mib(),
        "high_water_mib": high_water_mib(),
    }
    if arguments.release_after_relation:
        quotient.release_all_isotropic_transports()
    gc.collect()
    after = {
        "transport_records": int(quotient.retained_isotropic_transport_count()),
        "rss_mib": rss_mib(),
        "high_water_mib": high_water_mib(),
    }
    survivors = survivor_report(references)
    del references
    print(json.dumps({
        "event": "post-relation-release",
        "release_requested": arguments.release_after_relation,
        "owning_types": owner_types,
        "before": before,
        "after": after,
        "retained_rss_delta_mib": before["rss_mib"] - after["rss_mib"],
        "weak_survivors": survivors,
    }), flush=True)

    checked_again = row_contract(
        lattice, subgroup, "10000-after-release", related_lines, planes, incidences, "divided-class"
    )
    print(checked_again.report(), flush=True)
    assert checked_again.status is RowStatus.DECIDED
    assert endpoint_digest(lines, planes, incidences) == before_digest
    duplicated = row_contract(
        lattice,
        subgroup,
        "10000-duplicate-control",
        related_lines,
        planes,
        incidences + (incidences[0],),
        "divided-class",
    )
    assert duplicated.status is RowStatus.CONTRACT_VIOLATION
    assert duplicated.status.exit_status == 2

    spans = set()
    primitive = 0
    for position, cusp in enumerate(planes, start=1):
        span = cusp.span()
        assert span not in spans, position
        spans.add(span)
        plane = cusp.representative()
        violation = _plane_contract_violation(plane)
        assert violation is None, (position, violation)
        primitive += 1
        del plane
    assert primitive == len(spans) == arguments.planes
    summary = {
        "event": "bounded-result",
        "release_requested": arguments.release_after_relation,
        "planes": arguments.planes,
        "primitive_planes": primitive,
        "distinct_plane_spans": len(spans),
        "edges": len(incidences),
        "line_vertices": len(lines),
        "distinct_finite_keys": len(set(finite_keys.values())),
        "duplicate_status": duplicated.status.name,
        "endpoint_digest": before_digest,
        "retained_rss_delta_mib": before["rss_mib"] - after["rss_mib"],
        "post_representatives_rss_mib": rss_mib(),
        "high_water_mib": high_water_mib(),
        "baseline_high_water_mib": arguments.baseline_high_water_mib,
        "high_water_saving_mib": (
            arguments.baseline_high_water_mib - high_water_mib()
            if arguments.baseline_high_water_mib is not None
            else None
        ),
        "seconds": time.monotonic() - started,
    }
    print(json.dumps(summary), flush=True)

    if arguments.release_after_relation:
        assert after["transport_records"] == 0, after
        assert arguments.baseline_high_water_mib is not None
        assert high_water_mib() < arguments.baseline_high_water_mib - 4, summary
    else:
        assert after["transport_records"] == 0, {
            "acceptance": "carried_transport_retention",
            **summary,
            "after": after,
            "owning_types": owner_types,
        }
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
