r"""Certify one complete kernel incidence row and every representative of its cusps.

The mathematical expectations are the independently audited integral flag archive
(research Actions 44170494099): 527 line vertices, 189720 plane vertices, and
569160 edges in a (1080, 3)-biregular relation. Dutour Sikiric--Hulek,
arXiv:2302.01679v2, Lemma 3.6 supplies the double-coset reduction. The divided
class relation is checked by the maintained public driver; this certificate adds
an all-representative and all-span audit and a 2.5 GiB process-HWM bound.
"""

import argparse
import gc
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))

from coble_gamma_co_2_incidence_rows import RowStatus, run_row
from coble_kernel_plane_rows import _plane_contract_violation

from sage_extensions.all import *


EXPECTED = (569160, 527, 189720)
MEMORY_LIMIT_MIB = 2560


def high_water_mib():
    with open("/proc/self/status") as handle:
        for line in handle:
            if line.startswith("VmHWM:"):
                return int(line.split()[1]) / 1024
    raise AssertionError("VmHWM is unavailable")


def certify(label, cap):
    started = time.monotonic()
    lattice = NamedLattices.Tco
    stable = lattice.stable_orthogonal_group()
    match label:
        case "Otilde":
            subgroup = stable
        case "Otilde+":
            subgroup = lattice.stable_positive_orthogonal_group()
        case _:
            raise ValueError(label)
    outcome = run_row(lattice, subgroup, label, cap, "divided-class")
    print(outcome.report(), flush=True)
    if outcome.status is not RowStatus.DECIDED:
        return outcome.status.exit_status
    if outcome.counts != EXPECTED:
        print(json.dumps({"acceptance": "count_mismatch", "computed": outcome.counts, "expected": EXPECTED, "source": "research Actions 44170494099"}), flush=True)
        return RowStatus.COUNT_MISMATCH.exit_status

    # Carried transports are temporary construction data of the checked relation.
    # The remaining audit needs only the returned cusps, spans and incidences.
    subgroup.finite_character_quotient().release_all_isotropic_transports()
    gc.collect()

    spans = set()
    primitive = 0
    for position, cusp in enumerate(subgroup.cusps(2), start=1):
        span = cusp.span()
        if span in spans:
            print(json.dumps({"acceptance": "duplicate_plane_span", "position": position, "span": span[1]}), flush=True)
            return RowStatus.CONTRACT_VIOLATION.exit_status
        spans.add(span)
        plane = cusp.representative()
        violation = _plane_contract_violation(plane)
        if violation is not None:
            print(json.dumps({"acceptance": "invalid_representative", "position": position, "violation": violation}), flush=True)
            return RowStatus.CONTRACT_VIOLATION.exit_status
        primitive += 1
        del plane
        if position % 10000 == 0:
            print(json.dumps({"event": "representatives", "position": position, "distinct_spans": len(spans), "high_water_mib": high_water_mib(), "seconds": time.monotonic() - started}), flush=True)

    high_water = high_water_mib()
    summary = {
        "group": label,
        "edges_lines_planes": outcome.counts,
        "primitive_totally_isotropic_planes": primitive,
        "distinct_plane_spans": len(spans),
        "high_water_mib": high_water,
        "seconds": time.monotonic() - started,
    }
    if primitive != EXPECTED[2] or len(spans) != EXPECTED[2]:
        print(json.dumps({"acceptance": "representative_count_mismatch", **summary}, sort_keys=True), flush=True)
        return RowStatus.COUNT_MISMATCH.exit_status
    if high_water >= MEMORY_LIMIT_MIB:
        print(json.dumps({"acceptance": "memory_limit_exceeded", **summary}, sort_keys=True), flush=True)
        return RowStatus.CONTRACT_VIOLATION.exit_status
    print(json.dumps({"acceptance": "complete", **summary}, sort_keys=True), flush=True)
    return RowStatus.DECIDED.exit_status


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", required=True, choices=("Otilde", "Otilde+"))
    parser.add_argument("--cap", type=float, default=3400, help="public incidence-call budget in seconds; the outer whole-process bound is 3600 s")
    arguments = parser.parse_args(argv)
    return certify(arguments.group, arguments.cap)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
