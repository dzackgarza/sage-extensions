r"""Probe: the complete divided-class and certificate walks, with separated RSS.

The row is the one in ``results/issue585-the-walks-per-plane-retainer.md``:
``Otilde(T_Co) = ker rho`` and the planes of its parabolic split.  The first
phase is the preserved f70c082 divided-class walk: no flag or subobject is
constructed at a plane.  It records every candidate and its endpoint relation,
keyed by the exact divided-class orbit and the plane's Hermite span, and takes
RSS readings before any original certificate work can retain a parent.

With ``PROBE_PHASE=check``, a second, independent phase reconstructs every
original transported flag with ``quotient.transport_covering``.  At every one
of the ``3 * (PLANES - 1)`` candidates it decides geometric containment from
the actual lattice inclusions, compares the lattice line's divided-class pair
with the carried pair, and computes the original and alternate line keys.
Complete endpoint result sets, including both containment outcomes, are then
compared at the 10-, 100- and 1000-plane prefixes.  Stable keys, not transient
cusp identities, make those prefixes comparable.

The public calls are also compared with the independent flag row on the small
lattices in ``test_the_incidence_decided_by_divided_classes.sage``.  This probe
certifies the original sliced per-plane walk itself, rather than claiming to
materialize T_Co's whole public line row.
"""

import hashlib
import os
import sys
import threading
import time

START = time.monotonic()
PLANES = int(os.environ.get("PROBE_PLANES", "1000"))
PHASE = os.environ.get("PROBE_PHASE", "row")
CHECK = PHASE.endswith("check")
TRACE = "trace" in PHASE


def rss_mib():
    with open(f"/proc/{os.getpid()}/status") as handle:
        for line in handle:
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) / 1024
    return float("nan")


MARK = time.monotonic()
BANDS = []


def stage(label):
    global MARK
    now = time.monotonic()
    print(f"    {now - MARK:9.2f} s  {label}  rss {rss_mib():8.1f} MiB", flush=True)
    MARK = now


from sage_extensions.all import *  # noqa: F401,F403
from sage_extensions.categories.group.groups import _element_to_engine
from sage_extensions.categories.isotropic_orbits import (
    FlagType,
    _factors_through,
    _span_key,
)
from sage_extensions.categories.orthogonal_quotients import (
    _carried_divided_classes,
    _isotropic_line_class_points,
    _isotropic_line_image_key,
    _plane_parabolic_incidence_flags,
)


def _f70c_divided_class_action(quotient, isometry):
    r"""The divided-class action used by the preserved f70c082 route."""
    return _element_to_engine(
        quotient._discriminant_group, isometry.discriminant_morphism()
    )


lattice = NamedLattices.Tco
names = {str(label): lattice.module_generator(label) for label in lattice.module_generating_set()}
first = lattice.linear_combination(
    {"h": 2, "a1": -1, "a2": -1, "a3": -2, "a4": -2, "a5": -2, "a6": -2, "a7": -2, "a8": -2}
)
plane = lattice.primitive_isotropic_subobject(first, names["ep"])
subgroup = lattice.stable_orthogonal_group()
quotient = subgroup.finite_character_quotient()
stage("T_Co, Otilde and its character quotient")

family = tuple(plane.parabolic_stabilizer_generators())
quotient.register_isotropic_lift(
    plane,
    quotient.supergroup.one(),
    family,
    quotient._discriminant_group.one(),
)
stage(f"the plane's parabolic: {len(family)} generators")

SOURCE = "products" if PHASE.startswith("products") else "row"
if SOURCE == "products":
    # The row's split is one-off work of minutes under this VM's load, and the
    # per-plane work does not read the row: it reads the plane's span, the
    # lift's discriminant image and the three class pairs.  This mode takes the
    # planes as the images of the base plane under powers of one ambient
    # generator, so the per-plane cost and its retention are measured on the
    # same operations without paying the split.
    generators = tuple(lattice.Aut().group_generators())
    lifts = [quotient.supergroup.one()]
    planes = [plane]
    for position in range(1, PLANES):
        first = generators[position % len(generators)]
        second = generators[(position // len(generators)) % len(generators)]
        current = first * second
        lifts.append(current)
        planes.append(current.transport_isotropic_object(plane))
        quotient.register_isotropic_lift(
            planes[-1], current, family, quotient.image(current)["discriminant"]
        )
    stage(
        f"{len(planes)} planes, one registered lift each"
        f" (products of two of the {len(generators)} ambient generators)"
    )
else:
    splittings = quotient._iter_splitting_isometries_in_im_rho(family)
    first_splitting, first_discriminant = next(splittings)
    stage("the split's first lift")
    lifts = [first_splitting]
    planes = [first_splitting.transport_isotropic_object(plane)]
    quotient.register_isotropic_lift(
        planes[0], first_splitting, family, first_discriminant
    )
    for position in range(1, PLANES):
        splitting, discriminant_image = next(splittings)
        lifts.append(splitting)
        planes.append(splitting.transport_isotropic_object(plane))
        quotient.register_isotropic_lift(
            planes[-1], splitting, family, discriminant_image
        )
    stage(f"{len(planes)} planes of the row, one registered lift each")

basis = tuple(plane.inclusion().domain().module_generating_set())
vectors = tuple(plane.inclusion()(plane.inclusion().domain().module_generator(label)) for label in basis)
ambient_flag = lattice.isotropic_flag(vectors[0], vectors[1], flag_type=FlagType((1, 2)))
transported_flag = lifts[0].transport_isotropic_object(ambient_flag)
covering = _plane_parabolic_incidence_flags(subgroup, planes[0], transported_flag)
reference_pairs = tuple(
    _isotropic_line_class_points(lattice, flag.terms()[0]) for flag in covering
)
stage(f"the row's one covering ({len(covering)} flags) and its class pairs")

if TRACE:
    import tracemalloc

    tracemalloc.start(20)
snapshots = {}

MILESTONES = tuple(size for size in (10, 100, 1000) if size <= PLANES)
stable_line_keys = {}


def stable_line_key(key):
    r"""One process-independent key of an orbit of divided-class pairs."""
    if key not in stable_line_keys:
        stable_line_keys[key] = tuple(sorted(key))
    return stable_line_keys[key]


def stable_record(key, plane_span):
    r"""The exact line-orbit key and plane Hermite rows, without process ids."""
    return stable_line_key(key), plane_span[1]


def result_digest(records):
    r"""A reproducible digest beside, never instead of, the exact set comparison."""
    return hashlib.sha256(repr(sorted(records)).encode("utf-8")).hexdigest()


index = {}
walk = []
phases = {"product": [], "span": [], "morphism": [], "carry": [], "keys": []}
new_candidates = {}
new_results = set()
new_result_prefixes = {}
new_rss = {0: rss_mib()}
band = max(1, PLANES // 10)
mark = time.monotonic()
for position in range(1, PLANES):
    step = time.monotonic()
    lift = quotient.isotropic_lift_of(planes[position])
    if lift is None:
        raise AssertionError(f"plane {position} has no registered lift")
    spanned = time.monotonic()
    move = lift * ~lifts[0]
    produced = time.monotonic()
    action = _f70c_divided_class_action(quotient, move)
    acted = time.monotonic()
    carried_here = []
    for classes in reference_pairs:
        carried_here.append(_carried_divided_classes(classes, action))
    carried_done = time.monotonic()
    plane_span = _span_key(planes[position])
    for covering_position, carried in enumerate(carried_here):
        key = frozenset(quotient.isotropic_class_orbit(carried))
        if key not in index:
            index[key] = len(index)
        record = stable_record(key, plane_span)
        new_candidates[(position, covering_position)] = (carried, key, record)
        new_results.add(record)
    keyed = time.monotonic()
    walk.append(keyed - step)
    phases["span"].append(spanned - step)
    phases["product"].append(produced - spanned)
    phases["morphism"].append(acted - produced)
    phases["carry"].append(carried_done - acted)
    phases["keys"].append(keyed - carried_done)
    if position + 1 in MILESTONES:
        new_result_prefixes[position + 1] = frozenset(new_results)
        new_rss[position + 1] = rss_mib()
    if position < 10 or (position + 1) % band == 0 or position + 1 == PLANES:
        now = time.monotonic()
        BANDS.append(
            (
                position + 1,
                rss_mib(),
                1000 * sum(walk[-band:]) / min(band, len(walk[-band:])),
            )
        )
        if TRACE and position + 1 in (100, PLANES):
            snapshots[position + 1] = tracemalloc.take_snapshot()
            if len(snapshots) == 2:
                first, second = snapshots[100], snapshots[PLANES]
                growth = second.compare_to(first, "traceback")
                print(f"[trace] the {PLANES - 100} planes between 100 and {PLANES}:", flush=True)
                for statistic in growth[:6]:
                    frames = statistic.traceback.format()[-4:]
                    print(
                        f"[trace]   {statistic.size_diff / 1024:.1f} KiB"
                        f" in {statistic.count_diff} blocks"
                        f"  {' | '.join(frame.strip() for frame in frames)}",
                        flush=True,
                    )
        print(
            f"  [class walk plane {position + 1:6d}/{PLANES}] {now - mark:9.3f} s"
            f"  {1000 * sum(walk[-band:]) / min(band, len(walk[-band:])):7.3f} ms a plane"
            f"  rss {rss_mib():8.1f} MiB  keys {len(index)}"
            f"  candidates {len(new_candidates)} results {len(new_results)}"
            f"  [{' '.join(f'{name} {1000 * sum(values[-band:]) / min(band, len(values[-band:])):.2f}' for name, values in phases.items())} ms]",
            flush=True,
        )
        mark = now
stage(f"the divided-class walk over {len(walk)} planes")

old_walk = []
old_results = set()
old_result_prefixes = {}
old_rss = {}
old_rss_base = rss_mib()
comparisons = 0
agreements = 0
class_agreements = 0
key_agreements = 0
endpoint_agreements = 0
outcome_agreements = 0
contained_edges = 0
containment_nonedges = 0
slice_figures = {}
preserved_100 = None
if CHECK:
    for position in range(1, PLANES):
        start = time.monotonic()
        old_flags = quotient.transport_covering(lifts[0], covering, lifts[position])
        assert len(old_flags) == len(reference_pairs)
        plane_span = _span_key(planes[position])
        old_lines = []
        for covering_position, flag in enumerate(old_flags):
            line, old_plane = flag.terms()
            old_lines.append(line)
            carried, new_key, new_record = new_candidates[(position, covering_position)]
            old_pair = _isotropic_line_class_points(lattice, line)
            old_key = _isotropic_line_image_key(quotient, line)
            old_span = _span_key(old_plane)
            old_record = stable_record(old_key, old_span)
            contained = _factors_through(line.inclusion(), old_plane.inclusion())
            agree_class = str(old_pair) == str(carried)
            agree_key = old_key == new_key
            agree_endpoint = old_record == new_record and old_span == plane_span
            comparisons += 1
            class_agreements += int(agree_class)
            key_agreements += int(agree_key)
            endpoint_agreements += int(agree_endpoint)
            contained_edges += int(contained)
            containment_nonedges += int(not contained)
            if contained:
                old_results.add(old_record)
            old_incident = old_record in old_results
            new_incident = new_record in new_results
            outcome_agreements += int(old_incident == new_incident)
            agree = (
                contained
                and agree_class
                and agree_key
                and agree_endpoint
                and old_incident == new_incident
            )
            agreements += int(agree)
            if not agree:
                print(
                    f"  [DISAGREE plane {position} line {covering_position}]"
                    f" contained={contained} class={agree_class} key={agree_key}"
                    f" endpoint={agree_endpoint} old_incident={old_incident}"
                    f" new_incident={new_incident}",
                    flush=True,
                )
        quotient.release_isotropic_transports(old_lines)
        old_walk.append(time.monotonic() - start)
        if position + 1 in MILESTONES:
            size = position + 1
            expected = new_result_prefixes[size]
            old_result_prefixes[size] = frozenset(old_results)
            old_rss[size] = rss_mib()
            old_only = old_results - expected
            new_only = expected - old_results
            candidate_count = (size - 1) * len(covering)
            class_kb = (new_rss[size] - new_rss[0]) * 1024 / (size - 1)
            old_kb = (old_rss[size] - old_rss_base) * 1024 / (size - 1)
            slice_figures[size] = {
                "candidates": candidate_count,
                "agreements": agreements,
                "class_agreements": class_agreements,
                "key_agreements": key_agreements,
                "endpoint_agreements": endpoint_agreements,
                "outcome_agreements": outcome_agreements,
                "edges": contained_edges,
                "nonedges": containment_nonedges,
                "old_results": len(old_results),
                "new_results": len(expected),
                "old_only": len(old_only),
                "new_only": len(new_only),
                "old_digest": result_digest(old_results),
                "new_digest": result_digest(expected),
                "class_rss_mib": round(new_rss[size], 3),
                "class_kb_per_plane": round(class_kb, 3),
                "certificate_rss_mib": round(old_rss[size], 3),
                "certificate_kb_per_plane": round(old_kb, 3),
            }
            print(f"  [acceptance slice] {slice_figures[size]}", flush=True)
            assert comparisons == candidate_count, (
                f"planes={size}: compared {comparisons} of {candidate_count} candidates"
            )
            assert agreements == candidate_count, (
                f"planes={size}: complete agreements {agreements} of {candidate_count}: "
                f"class={class_agreements}, key={key_agreements}, "
                f"endpoint={endpoint_agreements}, outcomes={outcome_agreements}"
            )
            assert containment_nonedges == 0, (
                f"planes={size}: {containment_nonedges} transported lines are not "
                "contained in their transported plane"
            )
            assert not old_only and not new_only, (
                f"planes={size}: old-only {len(old_only)} records, "
                f"new-only {len(new_only)} records"
            )
            if size == 100:
                preserved_100 = {
                    "comparisons": comparisons,
                    "agreements": agreements,
                    "old_results": old_result_prefixes[size],
                    "new_results": new_result_prefixes[size],
                }

comparison_universe = (PLANES - 1) * len(covering) if CHECK else 0
steady_kb = None
if 100 in new_rss and 1000 in new_rss:
    steady_kb = (new_rss[1000] - new_rss[100]) * 1024 / 900
print(
    f"[probe] RESULT phase={'check' if CHECK else 'row'} planes={PLANES}"
    f" walk_ms={1000 * sum(walk) / len(walk):.4f}"
    f" keys={len(index)} edges={len(new_results)}"
    f" comparisons={comparisons} agreements={agreements}"
    f" comparison_universe={comparison_universe}"
    f" old_ms={1000 * sum(old_walk) / max(1, len(old_walk)):.3f}"
    f" slices={slice_figures}"
    f" class_kb_per_plane_from_100_to_1000={steady_kb}"
    f" preserved_100={preserved_100 is not None}"
    f" bands={[(size, round(mib, 1)) for size, mib, _ in BANDS]}"
    f" wall={time.monotonic() - START:.1f} s rss={rss_mib():.1f} MiB",
    flush=True,
)
assert comparisons == comparison_universe, (
    f"the checking walk compared {comparisons} of {comparison_universe} "
    "line-plane candidates"
)
assert agreements == comparison_universe, (
    f"the checking walk agreed at {agreements} of {comparison_universe} "
    "line-plane candidates"
)
if preserved_100 is not None:
    assert preserved_100["comparisons"] == 297
    assert preserved_100["agreements"] == 297
    assert preserved_100["old_results"] == preserved_100["new_results"]
    assert preserved_100["old_results"] <= old_results
    assert preserved_100["new_results"] <= new_results
