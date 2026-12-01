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
mark("group")
row = subgroup.cusps(2)
mark("row")
print(row.cardinality(), flush=True)
mark("cardinality")
first = row.ranking_map().inverse()(0)
mark("first")
second = row.ranking_map().inverse()(1)
mark("second")
print(row.ranking_map()(second), flush=True)
mark("inverse")
resumed = subgroup.cusps(2, resume_after=1)
assert next(iter(resumed)).span() == second.span()
mark("resume")
late = row.ranking_map().inverse()(94860)
mark("late")
print(late.span(), flush=True)
plane = second.representative()
mark("second representative")
quotient = subgroup.finite_character_quotient()
transport = quotient.isotropic_lift_of(plane)
mark("second transport")
assert transport in lattice.O()
assert transport.discriminant_morphism().is_one()
assert quotient._real_spinor_norm(transport).is_one()
mark("second membership")
base = next(iter(lattice.O().isotropic_orbit_representatives(2)))
mark("base")
assert transport.transport_isotropic_object(base) == plane
mark("transport equality")
classes, finite_order, image_order, class_index = quotient.plane_class_index(plane)
mark("class index")
print((len(classes), finite_order, image_order, class_index), flush=True)
faulthandler.cancel_dump_traceback_later()
