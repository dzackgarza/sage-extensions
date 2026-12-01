from __future__ import annotations

import gzip
import json
import subprocess
from collections import Counter
from pathlib import Path

TOTAL = 189720
PARTS = (
    Path("results/issue637-public-plane-census.jsonl.gz"),
    Path("results/issue637-public-plane-census-part-1.jsonl.gz"),
)


def main() -> None:
    records = []
    for path in PARTS:
        with gzip.open(path, "rt", encoding="utf-8") as stream:
            records.extend(json.loads(line) for line in stream)
    records.sort(key=lambda record: record["position"])
    assert [record["position"] for record in records] == list(range(1, TOTAL + 1))
    spans = {tuple(tuple(row) for row in record["span"]) for record in records}
    assert len(spans) == TOTAL
    for record in records:
        assert record["finite_class_order"] == 1981808640
        assert record["integral_stabilizer_image_order"] == 247726080
        assert record["class_index"] == 8
        assert record["certified_parabolic_generator_count"] == 28
        assert record["class_count"] == 4
        assert all(
            isinstance(entry, int)
            for image in record["transport_images"]
            for entry in image
        )
    index_counts = Counter(record["class_index"] for record in records)
    summary = {
        "complete": True,
        "planes": len(records),
        "distinct_primitive_isotropic_spans": len(spans),
        "class_index_counts": dict(index_counts),
        "finite_class_orders": sorted(
            {record["finite_class_order"] for record in records}
        ),
        "integral_stabilizer_image_orders": sorted(
            {record["integral_stabilizer_image_order"] for record in records}
        ),
        "certified_parabolic_generator_counts": sorted(
            {record["certified_parabolic_generator_count"] for record in records}
        ),
        "revision": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd="/repos/sage-extensions", text=True
        ).strip(),
        "parts": [str(path) for path in PARTS],
    }
    Path("results/issue637-public-plane-census-summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
