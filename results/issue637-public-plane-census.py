from __future__ import annotations

import argparse
import gzip
import json
import subprocess
import time
from collections import Counter
from itertools import islice
from pathlib import Path

from sage_extensions.catalogue import NamedLattices
from sage_extensions.categories.isotropic_orbits import _span_key

OUTPUT = Path("results/issue637-public-plane-census.jsonl.gz")
TOTAL = 189720


def coordinates(element):
    lattice = element.parent()
    return tuple(
        int(element.to_vector()(label)) for label in lattice.module_generating_set()
    )


def existing(output):
    if not output.exists():
        return set(), 0
    with gzip.open(output, "rt", encoding="utf-8") as stream:
        records = [json.loads(line) for line in stream]
    return {tuple(tuple(row) for row in record["span"]) for record in records}, len(
        records
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=TOTAL)
    parser.add_argument("--max-seconds", type=int, default=480)
    parser.add_argument("--output", default=str(OUTPUT))
    args = parser.parse_args()
    seen, completed = existing(Path(args.output))
    assert args.start == completed or completed == 0, (args.start, completed)
    started = time.monotonic()
    revision = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd="/repos/sage-extensions", text=True
    ).strip()
    lattice = NamedLattices.Tco
    subgroup = lattice.stable_positive_orthogonal_group()
    quotient = subgroup.finite_character_quotient()
    rows = iter(subgroup.cusps(2, resume_after=args.start))
    position = completed
    stage_times = {"root": 0.0, "family": 0.0, "index": 0.0, "images": 0.0}
    with gzip.open(args.output, "at", encoding="utf-8") as stream:
        for cusp in islice(rows, args.end - args.start):
            row_started = time.monotonic()
            position += 1
            plane = cusp.representative()
            assert plane.is_primitive() is True
            assert plane.is_totally_isotropic()
            assert int(plane.module_rank()) == 2
            span = _span_key(plane)
            assert span not in seen, (
                f"duplicate plane at position {position}: {span[1]}"
            )
            root, transport = quotient.transported_from_root(plane)
            stage_times["root"] += time.monotonic() - row_started
            family_started = time.monotonic()
            assert transport in lattice.O()
            assert transport.transport_isotropic_object(root) == plane
            family = tuple(quotient.certified_parabolic_generators(plane))
            assert len(family) == 28
            for generator in family:
                assert (
                    generator.domain().gram_tensor().pullback(generator)
                    == generator.domain().gram_tensor()
                )
            stage_times["family"] += time.monotonic() - family_started
            index_started = time.monotonic()
            classes, finite_order, image_order, index = quotient.plane_class_index(
                plane
            )
            stage_times["index"] += time.monotonic() - index_started
            images_started = time.monotonic()
            transport_images = [
                coordinates(transport(label))
                for label in transport.domain().module_generating_set()
            ]
            stage_times["images"] += time.monotonic() - images_started
            record = {
                "position": position,
                "span": span[1],
                "transport_source_span": _span_key(root)[1],
                "transport_images": transport_images,
                "finite_class_order": int(finite_order),
                "integral_stabilizer_image_order": int(image_order),
                "class_index": int(index),
                "certified_parabolic_generator_count": len(family),
                "class_count": len(classes),
            }
            stream.write(
                json.dumps(record, separators=(",", ":"), sort_keys=True) + "\n"
            )
            stream.flush()
            seen.add(span)
            if position <= 20 or position % 100 == 0:
                elapsed = time.monotonic() - started
                print(
                    f"CHECKPOINT position={position} elapsed={elapsed:.3f} stages={stage_times}",
                    flush=True,
                )
            if time.monotonic() - started >= args.max_seconds:
                summary = {
                    "revision": revision,
                    "status": "checkpoint",
                    "position": position,
                    "elapsed_seconds": time.monotonic() - started,
                }
                Path(
                    f"results/issue637-public-plane-census-job-{args.start}.json"
                ).write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
                print(json.dumps(summary, sort_keys=True), flush=True)
                return
    summary = {
        "revision": revision,
        "status": "complete" if position == args.end else "checkpoint",
        "position": position,
        "distinct_spans": len(seen),
        "elapsed_seconds": time.monotonic() - started,
    }
    Path(f"results/issue637-public-plane-census-job-{args.start}.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    assert position == args.end, summary
    assert len(seen) == args.end - args.start, summary
    index_counts = Counter()
    with gzip.open(args.output, "rt", encoding="utf-8") as stream:
        for line in stream:
            index_counts[json.loads(line)["class_index"]] += 1
    assert sum(index_counts.values()) == args.end - args.start
    assert index_counts == Counter({8: args.end - args.start}), index_counts
    print(
        json.dumps(
            {**summary, "class_index_counts": dict(index_counts)}, sort_keys=True
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
