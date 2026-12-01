from __future__ import annotations

import subprocess
import time
from itertools import islice

from sage_extensions.catalogue import NamedLattices
from sage_extensions.categories.isotropic_orbits import _span_key

started = time.monotonic()
print(
    f"revision={subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd='/repos/sage-extensions', text=True).strip()}",
    flush=True,
)
lattice = NamedLattices.Tco
subgroup = lattice.stable_positive_orthogonal_group()
print(f"groupConstructedSeconds={time.monotonic() - started:.6f}", flush=True)
rows = subgroup.cusps(2)
print(f"publicCuspsConstructedSeconds={time.monotonic() - started:.6f}", flush=True)
spans = set()
for position, cusp in enumerate(islice(rows, 4), start=1):
    plane = cusp.representative()
    assert plane.is_primitive() is True
    assert plane.is_totally_isotropic()
    assert int(plane.module_rank()) == 2
    key = _span_key(plane)
    assert key not in spans
    spans.add(key)
    print(
        f"plane={position} seconds={time.monotonic() - started:.6f} span={key[1]}",
        flush=True,
    )
print(f"returned={len(spans)} seconds={time.monotonic() - started:.6f}", flush=True)
