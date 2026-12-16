r"""Which exit of ``isotropic_line_stabilizer_image`` a stable subgroup of ``T_Co`` takes (#596).

For the subgroup named on the command line (``SOtilde+``, ``SOtilde`` or
``Otilde+``) on ``NamedLattices.Tco``, this evaluates the three conditions
under which ``OrthogonalCharacterQuotient.isotropic_line_stabilizer_image``
answers ``None`` for the one ambient primitive isotropic line row, on the
representative ``O(T_Co).isotropic_orbit_representatives(1)`` returns, which
is the one the subgroup row reads.  Each condition is printed with its own
time and the process's peak resident memory, then the method itself, so the
record names the exit that fires, and last the subgroup's whole line row with
its time and peak.
"""

import resource
import sys
import time

from sage_extensions.all import NamedLattices
from sage_extensions.categories.orthogonal_quotients import (
    _f2_rank,
    _split_signature_witness,
    general_image_certificate,
)


def peak_mib():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024


def step(label, thunk):
    started = time.monotonic()
    value = thunk()
    print(f"[596] {label}: {value!r} ({time.monotonic() - started:.1f} s, peak {peak_mib():.0f} MiB)", flush=True)
    return value


def ambient_line(lattice):
    representatives = tuple(lattice.Aut().isotropic_orbit_representatives(1))
    if len(representatives) != 1:
        raise ValueError(f"{lattice} has {len(representatives)} ambient primitive isotropic line orbits, not one")
    representative = representatives[0]
    label = next(iter(representative.module_generating_set()))
    return representative, representative.inclusion()(representative.module_generator(label))


def subgroup_named(lattice, name):
    stable = lattice.stable_orthogonal_group()
    special = lattice.SO()
    plus = lattice.O_plus()
    return {
        "SOtilde+": lambda: stable.intersection(special).intersection(plus),
        "SOtilde": lambda: stable.intersection(special),
        "Otilde+": lambda: stable.intersection(plus),
    }[name]()


def run(name):
    lattice = NamedLattices.Tco
    print(f"[596] subgroup {name} of {lattice}", flush=True)
    representative, vector = step("ambient line representative", lambda: ambient_line(lattice))
    step("divided discriminant class", lambda: lattice.divided_discriminant_class(vector))
    subgroup = step("subgroup", lambda: subgroup_named(lattice, name))
    quotient = step("finite character quotient", lambda: subgroup.finite_character_quotient())
    step("image labels", lambda: tuple(quotient._image_labels))
    step("has discriminant", lambda: quotient._has_discriminant)
    eichler = step("eichler_criterion_applies", lambda: lattice.eichler_criterion_applies())
    if not eichler:
        witness = step("exit 1 condition: _split_signature_witness is None", lambda: _split_signature_witness(lattice, vector) is None)
        if not witness:
            step("exit 2 condition: general_image_certificate != 1", lambda: general_image_certificate(quotient, representative) != 1)
    rank, labels = step("_sign_descent_rank", lambda: quotient._sign_descent_rank())
    patterns = step("line_stabilizer_sign_patterns", lambda: tuple(quotient.line_stabilizer_sign_patterns(vector)))
    step("exit 3 condition: pattern rank < sign space rank", lambda: (_f2_rank(patterns, len(labels)), rank, _f2_rank(patterns, len(labels)) < rank))
    answer = step("isotropic_line_stabilizer_image", lambda: quotient.isotropic_line_stabilizer_image(representative))
    print(f"[596] verdict {name}: {'None' if answer is None else type(answer).__name__}", flush=True)
    step("line row: isotropic_orbit_representatives(1).cardinality()", lambda: subgroup.isotropic_orbit_representatives(1).cardinality())


if __name__ == "__main__":
    run(sys.argv[1])
