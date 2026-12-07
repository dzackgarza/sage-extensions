r"""Measure the kernel plane row's own cost: the span row, with no representative built.

`#588`'s third acceptance bullet compares the plane row's old 12.29 GiB (69 570 B
and 5.98 ms a plane, one constructed subobject each) against *the span row's*
cost.  The full-row certificate (`results/issue588-kernel-incidence-acceptance.py`)
proves the whole run's peak, but a whole-run peak also carries the Sage process
and the split's coset tables, so it does not by itself say what the row costs.
This probe isolates the row:

  baseline   `VmHWM` after the lattice and the subgroup are built, before the row
  span row   `VmHWM` after `subgroup.cusps(2)` has been fully enumerated and
             retained -- the row as `#588` leaves it, one cusp per plane, each
             cusp a span and a registered finite element and no subobject

No `representative()` is called: building one per cusp is the full-row
certificate's job, and doing it here would measure that instead.

The two groups do not take the same route to their plane row, and the probe
must not hide that.  `cusps(2)` takes the proved direct Coble section
(`_coble_direct_plane_cusps`) only for `lattice.stable_positive_orthogonal_group()`;
for `stable_orthogonal_group()` it takes the generic
`_distinct_finite_ordered_set` over the emitted orbit representatives.  So the
`Otilde+` reading is the direct section's row (seconds), and the `Otilde`
reading is the generic build (tens of minutes, and the same build the
divided-class relation performs before it answers).  Both are reported, and the
seconds column says which is which.

`VmHWM` is the process high-water mark, so the second reading is a peak and not
a live-object census: a transient during the walk that the retained row does not
keep still counts against it.  That is the quantity `#588` bounded.
"""

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))

from sage_extensions.all import *


EXPECTED_PLANES = 189720
MEMORY_LIMIT_MIB = 2560


def high_water_mib():
    with open("/proc/self/status") as handle:
        for line in handle:
            if line.startswith("VmHWM:"):
                return int(line.split()[1]) / 1024
    raise AssertionError("VmHWM is unavailable")


def measure(label):
    started = time.monotonic()
    lattice = NamedLattices.Tco
    match label:
        case "Otilde":
            subgroup = lattice.stable_orthogonal_group()
        case "Otilde+":
            subgroup = lattice.stable_positive_orthogonal_group()
        case _:
            raise ValueError(label)
    baseline = high_water_mib()
    print(json.dumps({"event": "baseline", "group": label, "high_water_mib": baseline, "seconds": time.monotonic() - started}), flush=True)

    # The row `#588` leaves: spans and registered finite elements, one cusp a
    # plane, no constructed subobject.
    row = subgroup.cusps(2)
    planes = row.cardinality()
    after_row = high_water_mib()
    seconds = time.monotonic() - started
    row_mib = after_row - baseline
    summary = {
        "event": "span_row",
        "group": label,
        "plane_cusps": int(planes),
        "baseline_mib": baseline,
        "high_water_mib": after_row,
        "row_mib": row_mib,
        "bytes_per_cusp": row_mib * 1024 * 1024 / int(planes) if planes else None,
        "milliseconds_per_cusp": 1000 * seconds / int(planes) if planes else None,
        "seconds": seconds,
    }
    print(json.dumps(summary, sort_keys=True), flush=True)

    if int(planes) != EXPECTED_PLANES:
        print(json.dumps({"acceptance": "count_mismatch", "computed": int(planes), "expected": EXPECTED_PLANES}), flush=True)
        return 1
    if after_row >= MEMORY_LIMIT_MIB:
        print(json.dumps({"acceptance": "memory_limit_exceeded", "group": label, "high_water_mib": after_row, "limit_mib": MEMORY_LIMIT_MIB}), flush=True)
        return 1

    # Every cusp reads its span without building its plane, so this is the
    # row's own identity check and not a representative audit.
    spans = set()
    for cusp in row:
        spans.add(cusp.span())
    print(json.dumps({"event": "distinct_spans", "group": label, "distinct_plane_spans": len(spans), "high_water_mib": high_water_mib(), "seconds": time.monotonic() - started}, sort_keys=True), flush=True)
    if len(spans) != EXPECTED_PLANES:
        print(json.dumps({"acceptance": "duplicate_span", "group": label, "distinct_plane_spans": len(spans)}), flush=True)
        return 1
    print(json.dumps({"acceptance": "complete", "group": label, "plane_cusps": int(planes), "distinct_plane_spans": len(spans), "high_water_mib": high_water_mib()}, sort_keys=True), flush=True)
    return 0


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--group", required=True, choices=("Otilde", "Otilde+"))
    return measure(parser.parse_args(argv).group)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
