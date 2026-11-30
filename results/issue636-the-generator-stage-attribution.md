# The generator-stage attribution of `O(T_Co)`'s 101.583 s

**What ran and what did not.** No Sage interpreter on this VM can import this
library. The pinned image `~/sage-image` extracts to a source tree with no
`local/` prefix (`ls -d ~/sage-image/rootfs/sage/local` → absent) and no `sage`
on its `PATH` (`~/sage-image/run.sh /bin/bash -c 'command -v sage'` → `no-sage`),
and the host `sage` 10.8 (`/opt/math/bin/sage`) dies importing
`sage_extensions.catalogue`:

```
File ".../src/sage_extensions/rings/real.py", line 1322, in <module>
    RR = ExactRealField()
ValueError: base must be a subring of this ring
```

So the new instrumented call in `results/issue636-generator-stage-measurement.py`
(plain-Python syntax checked with `python3 -m py_compile`) **was not executed**,
and this record is an exact *attribution* of the already-purchased profile
`results/issue636-ambient-generators.log` (merge `6c2f8f9e3`, 102.888 s), not a
second run. Every stage below is identified in source; the wall times are that
log's `cumtime` values.

## 1. The four operations are the four expressions of one function

`sage_indefinite_port/indefinite/recursive.py:3041-3048`
(host port checkout `fcf209b785978a3cc724eb4bee34882ad18fd5d3`) is

```python
def _generation_step(self, lattice):
    model = self._model(lattice)                       # (1) nested model construction
    vector = model.splitting_vector()                  # (3) splitting transporters
    transporters = tuple(isometry for candidate in model.covering_vectors(...)
                          if (isometry := self.pointed_isometry(vector, candidate)) is not None)  # (3)
    return model.approximate_generators() + self.pointed_automorphism_generators(vector) + transporters  # (2)
```

| stage | owning operation | file:line |
| --- | --- | --- |
| 1 nested model construction | `_model` → `OrbitCoverModel.__init__` | `recursive.py:3035`, `eichler.py:888`, `eichler.py:371` |
| 2 pointed-automorphism generation | `pointed_automorphism_generators`, `approximate_generators` | `recursive.py:4085`, `eichler.py:909` |
| 3 splitting/covering transporters | `splitting_vector`, `covering_vectors`, `pointed_isometry` | `eichler.py:1081`, `eichler.py:1075`, `recursive.py:4202` |
| 4 finite transversal operations | `right_coset_transversal`, `stabilizer_of_lattice`, `right_cosets`, `finite_representation` | `eichler.py:499`, `eichler.py:470`, `rational_integral_stabilizers.py:514`, `:770` |

Stage 4 is nested inside stage 3: the splitting vector is found by
`one_representative` (`eichler.py:980`) → `right_coset_transversal` (`:499`).

## 2. Attribution of the 101.583 s

`_generation_step` = 98.443 s (1 call). Its three measured stage terms add up
exactly, leaving 5.415 s for `covering_vectors`, `approximate_generators` and the
own leaves of `pointed_automorphism_generators`:

| stage | measured term | calls | seconds | share of 98.443 |
| --- | --- | --- | --- | --- |
| 1 model construction | `_model` (`eichler.py:888`; δ `_source_hyperbolic_pair` 43.831) | 1 | **46.442** | 47 % |
| 3 splitting vector | `splitting_vector` (`eichler.py:1081`) | 1 | **30.971** | 31 % |
| 4 finite transversals | `right_coset_transversal` (`eichler.py:499`, `@cached_method`) | 1 | **30.543** | — (inside the 30.971) |
| 3 covering transporters | `pointed_isometry` (`recursive.py:4202`) | 6 | **15.615** | 16 % |
| 2 pointed automorphisms | `pointed_automorphism_generators` + `approximate_generators` + `covering_vectors` residual | — | **5.415** | 5 % |

The 5.415 s row is a residual of the three measured rows, not a separate profile
line: 46.442 + 30.971 + 15.615 + 5.415 = 98.443 s.

Inside stage 4: `stabilizer_of_lattice` (`eichler.py:470`, `@cached_method`)
10.986 s **+** `right_cosets` (`rational_integral_stabilizers.py:514`, `@cached_method`)
18.529 s = 29.515 s against `right_coset_transversal`'s 30.543 s, so the
transversal is those two operations and 1.0 s of its own; inside `right_cosets`,
`finite_representation` (`:770`) 14.625 s ⊃ `g_sets.from_finite_orbits` 14.127 s ⊃
`_orbit_words` 12.164 s.

Inside stage 1, the multiplicities are the internal cost of **one** hyperbolic-pair
search, not a per-object fan-out: `_source_find_isotropic` 87 calls (43.613 s),
`insert_vector` 54 (43.671 s), `_indefinite_lll` 761 (43.856 s),
`_indefinite_gram_schmidt` 11 246 (34.322 s), `_source_nearest_integer` 415 427.

The whole 101.583 s is reached through
`orthogonal_quotients.py:1197(index)` → `:935(image_order)` → `:671(_ambient_generators)`,
which needs `ambient.group_generators()` because the sign factor of a
spinor-kernel quotient is a function of each ambient generator. The
discriminant-only branch of `image_order` (`:960`) is the one that reaches
`discriminant_image_order()` and pays nothing here.

## 3. Verdict: no violated owner contract

- **(a) is not certified, only unsullied.** What the path supports is that
  nothing is substituted for a computation: `_ambient_generators` raises rather
  than substitutes when no finite family is retained
  (`orthogonal_quotients.py:684`), and `index()` refuses a non-dividing pair
  (`:1214`). But the value carries no independent certificate on this path —
  `index()` checks divisibility only, and `image_order`'s sign branch takes
  `int(libgap.Order(im_rho))` from the subgroup it just built. A wrong *value*
  would therefore not be caught here, so (a) stays unverified rather than
  answered; this turn looked for a violated contract, and no symptom of (a), (b)
  or (c) is present.
- **No forbidden construction-time computation.** `finite_character_quotient`
  is `@cached_method` (`categories/group/predicate_subgroups.py:545`) and its body
  only returns `OrthogonalCharacterQuotient(self)`; the quotient object therefore
  builds for free and the whole 101.583 s is charged to the explicitly requested
  `index()`. The 46.4 s constructor is `OrbitCoverModel`, a private engine object
  of `sage_indefinite_port`, not a preamble object; the preamble's
  instant-construction rule does not reach it.
- **No rising per-object cost from a named shared mechanism.** Every expensive
  stage is memoized once per lattice: `_model`'s `if lattice not in self._models`
  (`recursive.py:3037`), and `@cached_method` at `eichler.py:469`, `eichler.py:499`,
  `rational_integral_stabilizers.py:513`, `:769`. `_generation_step` itself ran
  **once**; the 761 LLL and 11 246 Gram–Schmidt calls are one reduction cascade
  inside it. A 102 s exact computation paid once is a constant exact-algorithm
  cost, which this turn's instruction says is not a defect to optimize.

**Therefore: no implementation change, and no replacement algorithm.** The
owning operations, if a later reduction is wanted, are `eichler.py:371`'s two
hyperbolic-pair searches (43.8 s, 47 %) and `eichler.py:499`'s right-coset
transversal (30.5 s, 31 %), both in the paused `sage-indefinite-port`; neither is
edited here.

## 4. What this does not establish

The full Otilde⁺ plane row (189 720 planes, 569 160 edges) is untouched, as
assigned. The second-`index()` memoization check the instrumented script performs
did not run, so "paid once" rests on the source-level memoization above and on the
single `_generation_step` call in the profile, not on a second timed call.
