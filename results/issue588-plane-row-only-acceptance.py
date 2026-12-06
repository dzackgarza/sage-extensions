r"""Measure the plane cusp row alone -- the call the issue prices at 12.29 GiB.

The issue's cost is `cusps(2)` of `Otilde(T_Co)` and `Otilde+(T_Co)`: 189720
cusps, measured at 69570 B and 5.98 ms a plane, 12.29 GiB for the row.  This
driver performs that one call and nothing else, then reads every cusp's span
(the row's whole name), so the peak it reports is the row's own.  The full
incidence row is measured separately by
`results/issue588-kernel-incidence-acceptance.py`.

It asserts the issue's two structural clauses on the row itself:

* the cardinality is 189720 and the distinct span count is 189720 -- the row
  identifies two cusps exactly when their sublattices agree;
* every cusp answers `representative()` with a primitive totally isotropic
  plane, by `tests/coble_kernel_plane_rows.py`'s own contract check -- run
  after the row's peak has been read, so the representative walk does not
  inflate the number that stands beside the issue's 12.29 GiB.
"""

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))

from coble_kernel_plane_rows import _plane_contract_violation

from sage_extensions.all import *


EXPECTED = 189720
MEMORY_LIMIT_MIB = 2560


def high_water_mib():
    with open("/proc/self/status") as handle:
        for line in handle:
            if line.startswith("VmHWM:"):
                return int(line.split()[1]) / 1024
    raise AssertionError("VmHWM is unavailable")


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", required=True, choices=("Otilde", "Otilde+"))
    arguments = parser.parse_args(argv)
    label = arguments.group
    started = time.monotonic()
    print(json.dumps({"event": "start", "group": label, "high_water_mib": high_water_mib()}), flush=True)

    lattice = NamedLattices.Tco
    match label:
        case "Otilde":
            subgroup = lattice.stable_orthogonal_group()
        case "Otilde+":
            subgroup = lattice.stable_positive_orthogonal_group()
        case _:
            raise ValueError(label)
    row_started = time.monotonic()
    plane_cusps = subgroup.cusps(2)
    row_seconds = time.monotonic() - row_started
    row_peak = high_water_mib()
    print(json.dumps({"event": "row_built", "group": label, "seconds": row_seconds, "high_water_mib": row_peak}), flush=True)

    count = int(plane_cusps.cardinality())
    if count != EXPECTED:
        raise AssertionError(f"the row has {count} cusps, not {EXPECTED}")

    spans = set()
    for cusp in plane_cusps:
        spans.add(cusp.span())
    print(json.dumps({"event": "spans", "distinct_spans": len(spans), "high_water_mib": high_water_mib(), "seconds": time.monotonic() - started}), flush=True)
    if len(spans) != EXPECTED:
        raise AssertionError(f"the row's {count} cusps have {len(spans)} distinct spans, not {EXPECTED}")

    for position, cusp in enumerate(plane_cusps, start=1):
        plane = cusp.representative()
        violation = _plane_contract_violation(plane)
        if violation is not None:
            raise AssertionError(f"plane cusp {position - 1} answers representative() with {violation}")
        del plane
        if position % 10000 == 0:
            print(json.dumps({"event": "representatives", "position": position, "high_water_mib": high_water_mib(), "seconds": time.monotonic() - started}), flush=True)

    final_peak = high_water_mib()
    summary = {
        "group": label,
        "plane_cusps": count,
        "distinct_spans": len(spans),
        "row_seconds": row_seconds,
        "row_high_water_mib": row_peak,
        "high_water_mib": final_peak,
        "seconds": time.monotonic() - started,
    }
    print(json.dumps({"acceptance": "complete" if final_peak < MEMORY_LIMIT_MIB else "over-budget", **summary}, sort_keys=True), flush=True)
    return 0 if final_peak < MEMORY_LIMIT_MIB else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
