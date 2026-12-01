from __future__ import annotations

import faulthandler

from sage_extensions.catalogue import NamedLattices
from sage_extensions.categories.isotropic_orbits import _span_key

faulthandler.enable()
faulthandler.dump_traceback_later(90, repeat=True)
rows = iter(
    NamedLattices.Tco.stable_positive_orthogonal_group().cusps(2, resume_after=94860)
)
cusp = next(rows)
print(_span_key(cusp.representative())[1], flush=True)
faulthandler.cancel_dump_traceback_later()
