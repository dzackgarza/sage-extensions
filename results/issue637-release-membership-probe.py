import faulthandler
import time
from sage_extensions.catalogue import NamedLattices

started = time.monotonic()
faulthandler.enable()
faulthandler.dump_traceback_later(45, repeat=True)


def mark(text):
    print(f"{time.monotonic() - started:.3f} {text}", flush=True)


lattice = NamedLattices.Tco
subgroup = lattice.stable_positive_orthogonal_group()
quotient = subgroup.finite_character_quotient()
row = subgroup.cusps(2)
mark("row")
selected = row.ranking_map().inverse()(0)
mark("selected")
quotient.release_isotropic_lift_of_span(selected.span())
mark("released")
print(selected in row, flush=True)
mark("membership")
print(row.ranking_map()(selected), flush=True)
mark("ranking")
resumed = subgroup.cusps(2, resume_after=1)
following = row.ranking_map().inverse()(1)
mark("following")
print(following in resumed, flush=True)
mark("following membership")
print(resumed.ranking_map()(following), flush=True)
mark("following ranking")
print(selected not in resumed, flush=True)
mark("negative resume membership")
faulthandler.cancel_dump_traceback_later()
