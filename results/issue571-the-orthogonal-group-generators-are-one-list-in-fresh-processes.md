# #571 — the orthogonal-group generators of one lattice are one list in fresh processes

Verdict: repaired at the sage-extensions owner, on the small lattice
`U + U + <-2>` (rank 5, signature (2, 3)) and re-measured on `T_Co`.

## Reproduction before the repair

`L = Lattices(ZZ)(U + U + <-2>)`, public call `tuple(L.Aut().group_generators())`.
`min(signature) = 2`, so `_edgewalk_orthogonal_group_generators`
(`src/sage_extensions/categories/lattice_engines.py:826`) declines and the
list is the port fallback of `LatticeIsometryMor._computed_group_generators`
(`src/sage_extensions/categories/lattice_morphisms.py:4873`).

Four fresh processes, same Gram, no seeding:

```
plain ceb8960b86c02e5b 27 92d3cce438512cd0
plain ceb8960b86c02e5b 27 0277346d39a2b545
plain ceb8960b86c02e5b 27 6fdcc3bdbcf8e7b1
plain ceb8960b86c02e5b 27 b12aafc2440f4e29
```

and shorter runs of the same probe reached 26 and 28 generators as well:

```
26 8c5df0c4cd51aec8   (PYTHONHASHSEED=0, unseeded random)
27 0e2f1b0e540bc704
27 560fc84892116d68
28 10a162d1b8d6c517
```

The reduced Gram was the same in every process
(`1730316d076df0ae`, the input form itself) and the change of basis was the
identity, so this is not hash ordering of a presentation: `PYTHONHASHSEED=0`
alone does not remove the variation.  Fixing `random.seed(0)` before the call
does make four fresh processes identical (4/4 count 28, digest
`2ef98d9152677582`), while the unseeded four are four different digests.

## Cause

`sage_indefinite_port/indefinite/indefinite_reduction.py`:

- line 10: `from random import choice, randrange`;
- line 108: `_random_signed_permutation(rank)` draws `4 * rank` transpositions
  and a sign per row from the process-global `random` module
  (`Indefinite_LLL.h:190-213`);
- line 159: `_compute_indefinite_reduction` applies that perturbation as the
  restart of the signed LLL loop until `2 * rank` consecutive nonimprovements
  (`Indefinite_LLL.h:215-319`);
- line 533: `indefinite_reduced_presentation` returns the chosen isometric
  presentation, memoised per lattice at line 538.

The generator recursion reduces first (`recursive.py:816`) and counts its
generators in that presentation (`recursive.py:847`, via
`eichler.py:863`).  One process is therefore self-consistent (the memo freezes
one random presentation), but every fresh process chooses another
presentation and the family computed in it differs in length and elements.
The randomness is in the paused port's file; the operation is re-exported by
sage-extensions, so the pin belongs to the sage-extensions boundary, not to
the port.

## Repair

`src/sage_extensions/categories/lattice_engines.py`:

- `_source_reduction_seed(lattice)`: SHA-256 of the Gram's integer rows, so the
  seed is a function of the presented form and not of the machine;
- `_pinned_source_randomness(lattice)`: a context manager that saves
  `random.getstate()`, seeds with that value, and restores the caller's stream.

Used at the two ports of the operation:

- `src/sage_extensions/categories/lattice_morphisms.py:4872-4875` — around the
  port call in `_computed_group_generators`;
- `src/sage_extensions/categories/lattices.py:10958-10971` — around the
  re-exported `Lattices.indefinite_reduction`.

No output is sorted or canonicalised; the port still computes its own family,
from one replayable perturbation sequence per Gram.

## After the repair, two fresh processes

```
U2m2 26 8c5df0c4cd51aec8 1.5     U2m2 26 8c5df0c4cd51aec8 1.5
U2m2 26 8c5df0c4cd51aec8 1.5     U2m2 26 8c5df0c4cd51aec8 1.5
Tco  377 98b55eca93d4bf52 26.63  Tco  377 98b55eca93d4bf52 26.47
```

The pre-repair two-process `T_Co` measurement in the same harness was
352 versus 392 generators; post-repair it is one list of 377 in both.

## Test

`tests/lattices/test_the_orthogonal_group_generators_are_process_deterministic.sage`:

- `test_the_small_indefinite_lattice_has_one_pinned_generator_list` pins the
  complete 26-entry row-action family for `U + U + <-2>`;
- `test_two_fresh_processes_return_the_same_generator_list` runs the public
  call in two fresh interpreters and compares their SHA-256 with the pinned
  list.

Both pass in 7.4 s in this VM's harness.  The host has Sage 10.8, not the
pinned 11.0.beta5, so the run used the session's `.scratch/issue571/boot108.py`
(Sage-11 `free_module` rank reading and parity without the missing
`_SageObject__custom_name` slot) plus the `sageparse` stub; those shims are
not in the commit.

Not verified: the full test suite, and the pinned `Sage 11.0.beta5` image is
not present in this container.  `tests/lattices/test_indefinite_reduction_public.sage`
still fails at its second assertion because `approximate_canonical_presentation`
does not exist in the port at `991b88b0`; that is independent of this change.
