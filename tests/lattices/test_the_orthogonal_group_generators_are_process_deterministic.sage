r"""The orthogonal-group generators of one lattice are equal in fresh processes (#571).

``L.Aut().group_generators()`` for ``U + U + <-2>`` (rank 5, signature
(2, 3)) reaches ``LatticeIsometryMor._computed_group_generators`` and, since
the signature is not (1, n), the ``sage_indefinite_port`` fallback.  The
port's ``indefinite_reduced_presentation`` restarts its signed LLL loop from
``_random_signed_permutation`` draws of the process-global ``random`` module
(``Indefinite_LLL.h:190-213``, ``:215-319``).  The reduction is memoized per
lattice, so one process is self-consistent; but two fresh processes drew
different perturbations and returned families of 26, 27 and 28 generators
for this one Gram.  The owner pins those draws to the SHA-256 of the Gram
(``lattice_engines._pinned_source_randomness``), so the family below is the
one family for this presented form, in every process.

The first test pins the whole list; the second runs the same public call in
two fresh interpreters and compares their lists with it.
"""

import hashlib
import json
import subprocess
import sys

from sage_extensions.all import *

_GRAM = (
    (0, 1, 0, 0, 0),
    (1, 0, 0, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 0, -2),
)

# Row-action matrices of the 26 generators, row-major, as returned by
# ``L.Aut().group_generators()`` for _GRAM on every process.
_EXPECTED = (
    (0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (-1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, -1),
    (0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1),
    (0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, -1, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (0, 0, -1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, -1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, -1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, -1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 2, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, 1, 0, -1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 2, 1),
    (1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 2, 0, 1),
    (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1),
    (0, 1, 0, 1, 0, 1, 0, 0, -1, 0, -1, 1, 1, 2, -1, 0, 0, 0, 1, 0, 0, 0, 0, 2, -1),
    (0, 1, 1, 0, 0, 1, 0, -1, 0, 0, 0, 0, 1, 0, 0, -1, 1, 1, 1, 0, 0, 0, 0, 0, 1),
    (1, 0, 1, 0, 0, 0, 1, -1, 0, 0, 0, 0, 1, 0, 0, 1, -1, 1, 1, 0, 0, 0, 0, 0, 1),
    (0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, -1),
    (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, -1, 0, 0, 2, 0, -1),
)

_SCRIPT = """
try:
    import boot108  # host Sage 10.8 harness; absent on the pinned Sage 11
except ImportError:
    pass
import sage.all
from sage_extensions.all import Lattices, ZZ
L = Lattices(ZZ)(%(gram)r)
group = L.Aut()
labels = tuple(L.module_generating_set())
rows = [
    tuple(int(entry) for label in labels for entry in iso(L.module_generator(label)).to_vector())
    for iso in group.group_generators()
]
print(hashlib.sha256(json.dumps(rows).encode()).hexdigest())
"""


def _generator_rows(lattice):
    r"""The row-action matrices of the selected family, read through the public call."""
    group = lattice.Aut()
    labels = tuple(lattice.module_generating_set())
    return tuple(
        tuple(
            int(entry)
            for label in labels
            for entry in isometry(lattice.module_generator(label)).to_vector()
        )
        for isometry in group.group_generators()
    )


def test_the_small_indefinite_lattice_has_one_pinned_generator_list():
    r"""The one family for this Gram: 26 isometries, pinned entry by entry."""
    lattice = Lattices(ZZ)(_GRAM)
    assert lattice.module_rank() == 5
    assert tuple(map(int, lattice.signature_pair())) == (2, 3)
    assert _generator_rows(lattice) == _EXPECTED


def test_two_fresh_processes_return_the_same_generator_list():
    r"""Two fresh interpreters of the same call return the pinned family."""
    script = "import hashlib, json\n" + _SCRIPT.replace("%(gram)r", repr(_GRAM))
    expected = hashlib.sha256(json.dumps([list(row) for row in _EXPECTED]).encode()).hexdigest()
    answers = [
        subprocess.run(
            [sys.executable, "-c", script],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        for _ in range(2)
    ]
    assert answers == [expected, expected]
