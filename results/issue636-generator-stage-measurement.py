"""Distinguish the four stages of O(T_Co)'s generator construction, exactly.

Stage 1  nested ``_generation_step`` model construction  (:meth:`_model` -> ``OrbitCoverModel.__init__``)
Stage 2  pointed-automorphism generation                  (``pointed_automorphism_generators``)
Stage 3  splitting/covering transporters                  (``splitting_vector``, ``covering_vectors``, ``pointed_isometry``)
Stage 4  finite transversal operations                    (cached ``right_coset_transversal``/``stabilizer_of_lattice``, read after the fact)

The top-level real call is ``lattice.stable_positive_orthogonal_group().finite_character_quotient().index()``
on the original T_Co with the full O(T_Co).  No lattice, subgroup, generator or
convention is substituted.  The second ``index()`` call distinguishes a
computed-once result from a per-object recomputation.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from collections import Counter

import faulthandler

faulthandler.enable()

from sage_extensions.catalogue import NamedLattices

import sage_indefinite_port.indefinite.eichler as _eichler
import sage_indefinite_port.indefinite.recursive as _recursive

RECORDS = {}
STARTED = time.perf_counter()


def note(message):
    print(f"[{time.perf_counter() - STARTED:9.3f}s] {message}", flush=True)


def owner_of(module, member):
    """The class of ``module`` whose own ``__dict__`` defines ``member``."""
    for value in vars(module).values():
        if isinstance(value, type) and member in value.__dict__:
            return value
    raise LookupError(f"{module.__name__} defines no class owning {member}")


def instrument(owner, name, stage, label=None, describe=None):
    """Wrap one plain callable, recording count, sizes and wall time. Never a cached_method."""
    original = getattr(owner, name)
    if hasattr(original, "cache") or hasattr(original, "f"):
        raise RuntimeError(f"refusing to wrap the cached method {name}")
    record = {"stage": stage, "name": name, "calls": 0, "returned": 0, "wall": 0.0}
    sizes = Counter()
    RECORDS[(stage, name)] = record
    record["sizes"] = sizes

    def wrapper(*args, **kwargs):
        size = None
        if describe is not None:
            try:
                size = describe(*args, **kwargs)
            except Exception as error:  # a size is evidence, never a reason to change the call
                size = f"unavailable:{type(error).__name__}"
        started = time.perf_counter()
        try:
            result = original(*args, **kwargs)
        finally:
            record["calls"] += 1
            record["wall"] += time.perf_counter() - started
        if size is not None:
            record["sizes"][str(size)] += 1
        if label is not None:
            try:
                if label(result):
                    record["returned"] += 1
            except Exception:
                pass
        return result

    wrapper.__name__ = f"instrumented_{name}"
    setattr(owner, name, wrapper)
    return record


def lattice_size(lattice):
    return f"rank={int(lattice.rank())} det={int(lattice.determinant())} even={lattice.is_even()}"


def vector_size(vector):
    return f"q={int(vector.q())} content={int(vector.content())}"


def returned_length(result):
    return len(tuple(result))


def not_none(result):
    return result is not None


model_class = owner_of(_eichler, "splitting_vector")
recursion_class = owner_of(_recursive, "_generation_step")
note(f"model class={model_class.__name__} recursion class={recursion_class.__name__}")

instrument(model_class, "__init__", 1, describe=lambda self, lattice: lattice_size(lattice))
instrument(recursion_class, "_generation_step", 1, describe=lambda self, lattice: f"O(rank={int(lattice.rank())})")
instrument(recursion_class, "pointed_automorphism_generators", 2, label=returned_length, describe=lambda self, vector: vector_size(vector))
instrument(model_class, "approximate_generators", 2, label=returned_length)
instrument(model_class, "splitting_vector", 3, label=not_none, describe=lambda self: lattice_size(self.lattice))
instrument(model_class, "covering_vectors", 3, label=returned_length, describe=lambda self, square, content: f"square={square} content={content}")
instrument(recursion_class, "pointed_isometry", 3, label=not_none, describe=lambda self, source, target: f"q={int(source.q())}->{int(target.q())}")

lattice = NamedLattices.Tco
note(f"lattice {lattice_size(lattice)}")
subgroup = lattice.stable_positive_orthogonal_group()
note(f"subgroup {subgroup}")
quotient = subgroup.finite_character_quotient()

first_started = time.perf_counter()
index_once = quotient.index()
first_wall = time.perf_counter() - first_started
note(f"first index()={index_once} wall={first_wall:.3f}s")
second_started = time.perf_counter()
index_twice = quotient.index()
second_wall = time.perf_counter() - second_started
note(f"second index()={index_twice} wall={second_wall:.3f}s")

note(f"index agrees on both calls: {index_once == index_twice}")

ambient = lattice.O()
generators = tuple(ambient.group_generators())
note(f"ambient O(T_Co) generator family size={len(generators)}")

summary = {
    "lattice": lattice_size(lattice),
    "index_first": index_once,
    "index_second": index_twice,
    "wall_first": round(float(first_wall), 6),
    "wall_second": round(float(second_wall), 6),
    "ambient_generator_family": len(generators),
    "stages": {
        f"{stage}:{name}": {
            "calls": int(record["calls"]),
            "wall": round(float(record["wall"]), 6),
            "nonzero_or_length": int(record["returned"]),
            "sizes": dict(record["sizes"]),
        }
        for (stage, name), record in sorted(RECORDS.items())
    },
}
print("@@MEASUREMENT@@ " + json.dumps(summary, sort_keys=True))
