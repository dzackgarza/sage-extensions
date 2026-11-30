from __future__ import annotations

import cProfile
import faulthandler
import os
import pstats
import signal
import subprocess
import sys
import time

from sage_extensions.catalogue import NamedLattices
from sage_extensions.categories.orthogonal_quotients import (
    _plane_orbit_from_parabolic_stabilizer,
)

LOG = "/tmp/opencode/issue636-otildeplus-profile.log"
PROF = "/tmp/opencode/issue636-otildeplus-profile.prof"
profiler = cProfile.Profile()
started = time.monotonic()


def note(message: str) -> None:
    print(f"[{time.monotonic() - started:9.3f}s] {message}", flush=True)


def capture(signum, frame) -> None:
    note(f"capture signal={signum}")
    faulthandler.dump_traceback()
    profiler.dump_stats(PROF)
    pstats.Stats(profiler).strip_dirs().sort_stats("cumulative").print_stats(60)
    pstats.Stats(profiler).strip_dirs().sort_stats("tottime").print_stats(60)
    note(f"profile={PROF}")
    os._exit(124)


signal.signal(signal.SIGALRM, capture)
faulthandler.enable()
faulthandler.dump_traceback_later(20, repeat=True)
signal.alarm(105)
revision = subprocess.check_output(
    ["git", "rev-parse", "HEAD"], cwd="/repos/sage-extensions", text=True
).strip()
note(f"revision={revision}")
lattice = NamedLattices.Tco
subgroup = lattice.stable_positive_orthogonal_group()
note("NamedLattices.Tco stable_positive_orthogonal_group constructed")
profiler.enable()
quotient = subgroup.finite_character_quotient()
note(f"finite character quotient index={quotient.index()}")
representative = next(iter(lattice.O().isotropic_orbit_representatives(2)))
note("first ambient rank-two representative returned")
note(f"parabolic complete={representative.is_parabolic_complete()}")
planes = _plane_orbit_from_parabolic_stabilizer(subgroup, representative)
note("parabolic splitting iterator constructed")
for position in range(3):
    plane = next(planes)
    note(f"ordinary Otilde+ plane representative {position} returned: {plane!r}")
profiler.disable()
profiler.dump_stats(PROF)
pstats.Stats(profiler).strip_dirs().sort_stats("cumulative").print_stats(60)
pstats.Stats(profiler).strip_dirs().sort_stats("tottime").print_stats(60)
note(f"profile={PROF}")
signal.alarm(0)
faulthandler.cancel_dump_traceback_later()
