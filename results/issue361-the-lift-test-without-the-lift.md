# #361: the `O(T_Co)` line row, from the 66.0 s baseline to current main

**Result on current main: `NamedLattices.Tco.Aut().isotropic_orbit_representatives(1)`
returns one representative — a rank-one primitive isotropic line with `q = 0` — in
**0.0885 s** in a plain uninstrumented Sage session (0.1045–0.1106 s in the diagnostic
runner, and 0.2568 s with four concurrent CPU-bound processes competing for the same four
CPUs), against the **66 s** target. On the lift route itself, one `T_Co` integral lift
locus at the marked vector `e_ep` (`div = 2`) builds the full, correct **131072** classes
in **2.23 s** on current main, against **62.55 s** at `c32f8c1374` and **3.22 s** at
`8a65d8da7` — while pre-`9fa28c1f51` baseline `1988bea` built only **1024** classes in
**0.94 s**.**

The regression from 66.0 s to 1017.69 s had three multiplicative ingredients: a
mathematical correctness repair (`9fa28c1f51` replaced the wrong 1024-class
transvection kernel with the true 131072-class union of lifting cosets, introducing 256
per-coset rational-isometry lift tests per locus and, initially, a 131072-element
ordered-set materialization); a per-candidate multiplier in the port
(`integral_parameter_classes` runs once per candidate reduction torsor of the port's
`_isotropic_pointed_isometry`, each with its own cache, and the candidate count varies
even from run to run on the same commit, as measured below with `PYTHONHASHSEED`); and
CPU contention on 4-vCPU VMs (the 66.0 s baseline was recorded quiet, the 424.5 s
locus-union row was recorded quiet, and 1017.69 s was recorded on a VM carrying four
other container jobs). Current main resolves both the public row and the lift locus:
the lift test is now pure coordinate arithmetic over `QQ` (`isotropic_lifts._integral_lift`),
and for `T_Co`'s scaled odd-rank unimodular form the public line row answers directly
from a proved transitivity theorem (`isotropic_orbits.py`, commit `36c1d779b`) without
constructing any lift locus at all.

## 1. Fresh measurements on one machine (2026-12-31)

Hardware and runtime for every measurement in this section:

- CPU: AMD EPYC 9V74 80-Core Processor host slice, **4 logical CPUs**
  (`len(os.sched_getaffinity(0)) == 4`), topology 2 cores × 2 SMT threads per core;
  RAM 16 GiB (`15983 MiB` total).
- Runtime: SageMath `11.0.rc0` (release 2026-12-05), Python `3.14.11`, `/sage/.venv`.
- Timing: unprofiled `time.perf_counter()`. No `cProfile` and no statistical sampler in
  these runs. Benchmark processes were run **strictly one at a time**; each run records
  `/proc/loadavg` immediately before and after. Module file paths
  (`sage_extensions`, `isotropic_lifts.py`, `lattice_engines.py`, `sage_indefinite_port`)
  were printed by each runner to confirm the intended tree and port were imported.
- Historical tree snapshots were run from detached git worktrees (`1988bea`,
  `c32f8c1374`, `8a65d8da7`), with no file overrides (`isotropic_lifts.py` and
  `lattice_engines.py` both loaded from `TREE_SRC`). Current main was
  `2aae4f84dcee997031b7d071bfa52dbc49677369` (`origin/main` at measurement time).
- Port commits used: `991b88b095a42a1e3679569ea42328c900c120f6` (`991b88b0`, 2026-11-06,
  the port explicitly bound for the #286 `T_Co` rows in `results/issue286-tco-rows.md`),
  and `08a9f75a0d430a838928b180a6e3d2b281c2bb78` (`08a9f75a`, 2026-12-24, the checkout at
  `/repos/sage-indefinite-port`). Port revision matters because the port's candidate
  generation decides how many lift loci the lift route builds; the two are never mixed
  in a single comparison row below.

### 1.1 The public row `NamedLattices.Tco.Aut().isotropic_orbit_representatives(1)`

Timed region is the public call (`WALL_CALL_RETURN`) and the public call plus
`list(lines)` (`WALL_WITH_LIST`); the two differed by less than 0.0001 s in every run.
Every run returned `COUNT = 1`, `module_rank() = 1`, `is_primitive() is True`, and
`q(generator) = 0`.

The locus columns are **diagnostic instrumentation only**: a wrapper around
`IsotropicReductionLiftTorsors.ParentMethods.integral_parameter_classes` timed each
call (including cache misses). Call counts and locus wall sums below diagnose where the
row's wall time goes; they are not efficiency metrics. One plain uninstrumented session
with no wrapper installed (`from sage_extensions.all import *`) measured
`NamedLattices.Tco.Aut().isotropic_orbit_representatives(1)` at **0.08849 s** (load
`0.55 → 0.75`, count 1, rank 1, primitive, `q = 0`).

| tree | port | row wall incl. `list` | locus builds (count) | locus build durations (s) | locus wall sum (share of row) | load before → after (1-min) |
| --- | --- | ---: | ---: | --- | ---: | --- |
| `1988bea` (`9fa28c1f51^`), unseeded run A | `991b88b0` | **80.52 s** | 10 | 0.622, 0.621, 0.578, 0.616, 0.965, 1.001, 1.037, 0.856, 1.582, 0.929 | 8.81 s (10.9%) | 0.57 → 1.10 |
| `1988bea` (`9fa28c1f51^`), unseeded run B | `991b88b0` | **57.67 s** | 1 | 1.054 | 1.05 s (1.8%) | 0.78 → 1.08 |
| `1988bea`, `PYTHONHASHSEED=0` | `991b88b0` | **78.09 s** | 8 | (not printed individually) | 6.97 s (8.9%) | 1.26 → 1.24 |
| `1988bea`, `PYTHONHASHSEED=1` | `991b88b0` | **61.54 s** | 3 | (not printed individually) | 2.44 s (4.0%) | 1.22 → 1.24 |
| `c32f8c1374` | `991b88b0` | **614.24 s** | 3 | 235.141, 158.212, 156.177 | 549.53 s (89.5%) | 0.93 → 1.41 |
| `8a65d8da7` | `991b88b0` | **130.48 s** | 9 | 6.732, 5.846, 4.355, 5.794, 4.132, 8.069, 4.240, 13.749, 6.293 | 59.21 s (45.4%) | 1.17 → 1.35 |
| `2aae4f84d` (current main) | `991b88b0` | **0.1106 s** | 0 | — | 0 s | 1.35 → 1.35 |
| `2aae4f84d` (current main) | `08a9f75a` | **0.1045 s** | 0 | — | 0 s | 1.32 → 1.32 |
| `2aae4f84d` (current main), 4 concurrent CPU-bound spinners | `08a9f75a` | **0.2568 s** | 0 | — | 0 s | 1-min avg 1.27 before and after; 4 spinners running throughout |

How to read this table without overclaiming:

- `1988bea` is the exact parent of `9fa28c1f51` (`git rev-parse 9fa28c1f51^` =
  `1988beaa9d856a8319bfab6b413b2d360a362f0d`), i.e. the code that ran before
  `9fa28c1f51`. Its wall time on this machine varied from **57.67 s to 80.52 s** across
  four runs of the *same tree and port* at load ~1. Setting `PYTHONHASHSEED` to 0 and 1
  produced 8 locus builds (78.09 s) and 3 locus builds (61.54 s) respectively, while two
  unseeded processes produced 1 locus build (57.67 s) and 10 locus builds (80.52 s).
  This is direct experimental evidence that hash-seed-dependent iteration order changes
  how many candidates the port tests before returning on this tree, and that each extra
  candidate costs several seconds even in the wrong-locus kernel-only code (outside
  `integral_parameter_classes` as well as inside it: non-locus wall was 56.61 s for 1
  locus, 59.09 s for 3 loci, 71.12 s for 8 loci, and 71.71 s for 10 loci). So the recorded
  **66.0 s** quiet baseline (#329) sits squarely inside `1988bea`'s measured range on
  this 4-CPU machine, and **single unseeded row totals cannot be compared across commits
  without also reporting candidate/locus counts** — which is why §1.2 below also times
  one fixed locus with candidate variance removed.
- On the fixed port `991b88b0`, moving from `c32f8c1374` to `8a65d8da7` cut the sum of
  locus-build wall times inside the row from **549.53 s to 59.21 s** even though
  `8a65d8da7` built *more* loci (9 vs 3, average ~6.58 s per locus vs ~183.18 s for those
  three particular loci at `c32f8c1374`). With `991b88b0` the `8a65d8da7` lift-route row
  on this machine was **130.48 s** — still above 66 s, because its remaining ~71.3 s is
  non-locus port/reduction machinery that also dominated the `1988bea` baseline.
- Current main's public row does not use the lift route at all (0 locus builds in every
  run; §2(e)). Its **0.0885–0.1106 s** unloaded and **0.2568 s** under 4-process CPU
  saturation are ~**257× to 632×** faster than the 66 s target on this 4-logical-CPU
  container hardware, and return the same single `O(T_Co)` primitive isotropic line
  orbit (Dolgachev–Kondō, Izv. Math. 77:3 (2013), §3 eq. (3.6), p. 513 and
  `thm:unpolarized-cusps` as cited in `results/issue286-tco-rows.md`).

### 1.2 One fixed `T_Co` locus (`e_ep`, identity reduction)

To compare the locus method itself without candidate-count variance, one process per
tree built the identical specimen sequentially: `L = NamedLattices.Tco`, marked vector
`e_ep` (first module generator with `q = 0`, label `ep`; `L.q(e_ep) = 0`,
`L.div(e_ep) = 2`), `reduction = L.primitive_isotropic_subobject(e_ep).isotropic_reduction()`,
and `torsor = reduction.rational_lifts(reduction, reduction.Isom(reduction).identity())`.
Port for all four rows: `991b88b0`. Timed region: `torsor.integral_parameter_classes()`
alone (`TORSOR_SETUP_SECONDS` for building `L`, the marked vector, reduction and torsor
took 0.955–1.830 s and is excluded). Because `integral_parameter_classes` returns a lazy
image set on `c32f8c1374`, `8a65d8da7` and current main, `cardinality()` and `is_empty()`
are timed separately as well; neither forces enumeration of all 131072 isometries
(both returned in ≤0.0003 s).

| tree | period `m` | `|P/mP|` (measured) | locus cardinality (measured) | locus build wall | `cardinality()` / `is_empty()` | load before → after |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `1988bea` (`9fa28c1f51^`) | 4 | 262144 (`4^9`) | **1024** (`= |K|`) | **0.9355 s** | 0.0000 / 0.0001 s | 1.07 → 1.23 |
| `c32f8c1374` | 4 | 262144 (`4^9`) | **131072** | **62.5542 s** | 0.0002 / 0.0002 s | 1.23 → 1.30 |
| `8a65d8da7` | 4 | 262144 (`4^9`) | **131072** | **3.2191 s** | 0.0003 / 0.0002 s | 1.30 → 1.35 |
| `2aae4f84d` (current main) | 4 | 262144 (`4^9`) | **131072** | **2.2291 s** (an earlier standalone run gave 2.1927 s) | 0.0002 / 0.0001 s | 1.41 → 1.37 |

These directly measured cardinalities settle the parameter arithmetic and correct a
transcription discrepancy in an intermediate note:

- Measured `integral_parameter_period()` on `T_Co` is **`m = 4`** and measured
  `|P/mP| = 262144 = 4^9`. At `1988bea` (which returns `K` itself) the measured locus
  cardinality is **`|K| = 1024`**. Hence `[P/mP : K] = 262144 / 1024 = 256` `K`-cosets
  to test. At `c32f8c1374` and later the measured locus cardinality is **131072** =
  `128 × 1024`, i.e. **128** of the 256 coset representatives pass and each passing
  coset contributes `|K| = 1024` classes.
- `results/issue322-lift-locus-counts.md` wrote "512 on `T_Co` at `m = 2`" and "every
  locus enumerates the same 512 cosets on `T_Co` at `m = 2`". That note assumed `m = 2`;
  the measured period on `T_Co` is `m = 4` with `256` cosets of size `1024`, matching
  `TRAPS.md` ("256 representatives on `T_Co` instead of 262144 classes, and
  `|locus| = 128 * 1024 = 131072`") and `results/issue310-basis-independence.md`
  ("the 256 per-coset lift tests"). The 256 tested representatives and 131072 true locus
  classes are the numbers consistent with the measured `|P/mP| = 262144` and `|K| = 1024`.

## 2. Explaining the wall-time chain 66.0 s → 424.5 s / 770.73 s / 1017.69 s → 100.06 s → ~0.1 s

### (a) Why the pre-`9fa28c1f51` baseline took 66.0 s: it computed a 128× smaller, wrong locus

`133941f6f` (present in `1988bea = 9fa28c1f51^`) replaced an earlier brute-force listing
of all `P/mP` parameter classes with the Smith-form kernel `K` of `a + mP ↦ s(a) + L'`,
returned as `finite_ordered_set` of its **1024** elements. It performed **zero**
per-coset lift tests and required an integral base point. On this machine `K` at `e_ep`
takes 0.94 s to build and sums to 1.05–8.81 s across 1–10 builds in `1988bea` rows — most
of the 66.0 s quiet baseline is port/reduction candidate machinery *outside*
`integral_parameter_classes` (and varies with candidate count; §1.1).

That kernel is **not** the lift locus when the marked isotropic vector has divisibility
`d > 1`. By Eichler's transvection formula (Gritsenko–Hulek–Sankaran, arXiv:0810.1614,
§3.1, equations (4)–(5), printed pp. 8–9):

    E_{f,x}(y) = y + b(y,x) f - (q(x)/2) b(y,f) f - b(y,f) x .

`E_{f,x}` is integral and integrally invertible whenever `x ∈ L'` (`L'` even, so
`q(x)/2` is integral; `E_{f,x}^{-1} = E_{f,-x}` by (5)). The converse fails when
`div(f) > 1`: then `x = f/2` has `q(x) = q(f)/4 = 0` and `b(y,x) = b(y,f)/2`, and
`b(y,f)` is even on `T_Co`, so

    E_{f,f/2}(y) = y + (b(y,f)/2) f - 0 - b(y,f)(f/2) = y

is the identity — an integral, integrally invertible isometry at the parameter
`f/2 ∉ L'`. Here `T_Co = <2> + (U + E8(-1))(2)` is an even lattice of Gram content 2
(measured: `module_rank() = 11`, `signature_pair() = (2, 9)`, `form_content() = 2`,
`determinant() = -2048`), every pairing `b(y,f)` is even, and `TRAPS.md` records `d = 2`
for every basis vector of `T_Co`; we measured `L.div(e_ep) = 2` directly. Consequently
the true locus is a union of `K`-cosets strictly larger than `K`: on `T_Co` it has
131072 classes while `K` has 1024, so the 66.0 s baseline reported **1/128 of the true
locus, dropping 130048 of the 131072 lifting classes**. The small controls pin the same
defect: `U(2) + U(2)` returned 4 of 16 integral classes and `U(4) + <2>` returned 2 of 4
(`TRAPS.md` entry `#322: the lift locus is the kernel only when the marked vector has
divisibility one`, and `tests/lattices/test_the_integral_lift_locus_is_a_union_of_transvection_cosets.sage`).
**The 66.0 s baseline is therefore not a valid implementation to restore; the 66 s
target must be met on the correct 131072-class mathematics.**

### (b) What `9fa28c1f51` changed, and why it cost 424.5 s quiet and >1000 s loaded

`9fa28c1f51` (2026-11-11, "fix: The integral lift locus is the union of its transvection
cosets") fixed the mathematics in `isotropic_lifts.py`:

1. Keep `K` (`|K| = 1024`) and enumerate one representative per `K`-coset in `P/mP` —
   256 coset representatives on `T_Co` instead of listing all 262144 classes.
2. Test each of the 256 representatives by `lifts_integrally`, which for each class did:
   `quotient.preimage(residue)` through the owned module quotient, then
   `parameterization(parameter)` — building the owned rational Eichler transvection
   `eichler_transvection(f, s(a))` entry by entry through owned ring arithmetic and
   composing it with `base_point()` and the torsor map — then `integral_restriction`
   (via torsor membership / `integral_restriction(source, target)`).
3. List all 128 passing cosets × `|K| = 1024` classes = **131072** owned quotient-module
   classes into one `finite_ordered_set`.

Recorded cost per `T_Co` locus at `9fa28c1f51` on a quiet 4-CPU VM (#329; `TRAPS.md`;
`results/issue310-basis-independence.md`, "Follow-up to file (speed, after #286)"):

    86.5 s = 36.2 s for the 256 lift tests (~0.141 s each) + 46.6 s for the finite_ordered_set hash pass over 131072 classes

(adding the 131072 elements took 0.2 s; hashing them dominated the ordered set). Where
the lift-test share goes is shown by the later profile of the unchanged lift test at
`7761145` (§4; `isotropic_lifts.py` at `7761145` is byte-identical to `c32f8c1374`'s, md5
`5e396e674dea66968999ccdd100b421a`, and `7519715a51` / `9fa28c1f51` share md5
`fe905561f52fbe57d92c8f3833cfb158`): 85.0% of the profiled row in `lifts_integrally`,
split into torsor membership 39.0%, `eichler_transvection` 35.3%, `integral_restriction`
7.4% and `preimage` 5.2%, with 51.5% of leaf time in owned-ring element
construction/conversion (`ring_foundation.py`) and 15.3% in Sage category membership
(`category.py`). In other words, the measured slowness is constructing and
interrogating full owned rational isometries per coset and hashing 131072 owned module
elements — not the Smith form or group theory — multiplied across candidate torsors.

### (c) The candidate multiplier and the exact provenance of 1017.69 s vs 770.73 s

**Once per candidate torsor, not once per public call.** `integral_parameter_classes`
is a `@cached_method` on `IsotropicReductionLiftTorsors`, but the port's
`_isotropic_pointed_isometry` (`sage_indefinite_port/indefinite/recursive.py:1720` in
port `991b88b0`) builds a fresh `torsor = source_reduction.rational_lifts(target_reduction, reduced)`
for each candidate reduction isometry `reduced` returned by `self.isometry(...)` and
asks `torsor.integral_members()` about it. Each candidate torsor therefore has its own
cache. `results/issue322-lift-locus-counts.md` §2 measured this directly with a stack-printing
wrapper: calls began at 34.7, 232.7, 386.1, 548.7, 856.5, 1042.4, 1237.6 and 1557.6 s, all
from `_integral_lift_locus ← integral_members ← recursive.py:1720 _isotropic_pointed_isometry`,
8 candidates entered by 1557.6 s at 150–320 s between successive call starts, with the
ambient call still not returned at that harness's cap. Our `PYTHONHASHSEED` runs on
`1988bea` (§1.1) show that even at fixed tree and port, different processes build
different numbers of candidate torsors (1, 3, 8 or 10) before returning.

**Exact provenance of the numbers quoted in #361's body.** They were not all measured
on the same commit or the same load, despite the issue body's phrasing "at c32f8c1374
... 1017.69 s alone and 770.73 s inside its test":

- **66.0 s**: recorded quiet before `9fa28c1f51` (#329; #322 comment `6792039524` dated
  2026-11-11; `TRAPS.md`). Wrong kernel-only locus (`|K| = 1024` classes, no lift tests).
  Reproduced here on `1988bea` in the 57.67–80.52 s range (quiet-ish 4 CPUs, load ~0.6–1.3).
- **424.5 s quiet / 1673 s under two other jobs**: recorded at `9fa28c1f51` (#329; #322
  comment `6792039524`; `results/issue310-basis-independence.md:112–122`, 11 locus calls
  in that run). This is the cleanest same-machine, same-CPUs measure of `9fa28c1f51`'s
  regression: **66.0 s → 424.5 s quiet is a 6.4× slowdown** from the coset lift tests and
  the 131072-class listed union alone, before any foreign load.
- **1017.69 s**: recorded by #292 in commit `4b0a59c19` (author date 2026-11-11T08:58:48Z)
  and closing comment `6793044946` for `NamedLattices.Tco.O().isotropic_orbit_representatives(1)`
  at tree **`7519715a51`** ("2026-11-11T08:04:57Z"). Commit `4b0a59c19`'s message states
  verbatim: "the call directly: 1017.69 s, 1 representative, peak Python RSS 1125 MiB",
  "this file: 1 passed in 1165.77 s, peak Python RSS 1664 MiB under a 6144 MiB guard ...
  on a VM carrying four other container jobs -- the same row is recorded at 424.5 s
  quiet and 1673 s \"under two other jobs on the same 4 CPUs\"". We verified:
  - `7519715a51` is an **ancestor** of `c32f8c1374` (merged 2026-11-11T14:48:24Z, ~7 hours
    *after* `7519715a51`); so 1017.69 s was **not** measured at `c32f8c1374`.
  - `git show 7519715a51:src/sage_extensions/categories/isotropic_lifts.py | md5sum` =
    `fe905561f52fbe57d92c8f3833cfb158`, byte-for-byte identical to `9fa28c1f51`'s
    `isotropic_lifts.py`. So `1017.69 s` ran `9fa28c1f51`'s listed-union locus code on a
    VM carrying four other container jobs.
  - (The docstring of `tests/lattices/test_the_coble_lattice_line_orbit_call_returns.sage`
    originally called 1017.69 s "a less loaded machine"; `4b0a59c19`'s own commit message and
    #292's closing comment are the primary record and state four other container jobs. The
    test docstring now records four other container jobs and cites this file.)
- **770.73 s**: measured at **`c32f8c1374`** with port **`991b88b0`** as the row inside
  its committed test during the #286 gate run of four test files (`8 passed in
  783.30 s`, row itself `770.73 s`), on a 4-CPU machine with three foreign heavy jobs
  and load average falling from `7.5` to `2.5` (`results/issue286-locus-index.md:72–77`,
  "The gate", and `results/issue286-tco-rows.md:36–37`). A first gate attempt at a
  3900 s cap "was killed by a load spike of 14-24 (`launcher exit: 124`)" (verbatim from
  `results/issue286-locus-index.md:76–77`); the re-run at a 7200 s cap passed. Our
  unprofiled re-run of full tree `c32f8c1374` on
  this machine with the same port `991b88b0` at low load (`0.93 → 1.41`) gives
  **614.24 s** (`549.53 s` = 89.5% of it inside the 3 `integral_parameter_classes`
  calls, which individually took 235.141, 158.212 and 156.177 s), sitting on the same
  curve between `424.5 s` quiet (`9fa28c1f51`, 11 loci, ~36.2 s tests + 46.6 s set pass
  per locus) and `770.73 s` at `c32f8c1374` under load 7.5→2.5 with three foreign jobs
  and `1017.69 s` under four other container jobs.
- That per-locus cost under heavy foreign load is independently corroborated by a
  controlled same-window phase measurement in `results/issue286-locus-index.md:42–54`
  ("Measured, before and after, one machine, one load window"): on `T_Co`'s
  identity-marking torsor on a 4-CPU VM carrying three foreign heavy jobs (load
  average 14–19 throughout both runs, compared only within that window), the 256
  representative lift tests alone took **213.92 s** (pristine `fd625409d5`, 128
  passing) and **235.79 s** (indexed, i.e. `c32f8c1374`'s shape, also 128 passing).
  At ~200–240 s per locus under such load, only a handful of candidate loci (say 3–5)
  already accounts for 700–1100 s of locus time — the regime of both `770.73 s` and
  `1017.69 s`.
- Those 3 candidate locus builds at `c32f8c1374` in our run cost 156–235 s each inside
  the public row even at load 0.93 → 1.41, whereas our fixed identity-marking `e_ep`
  torsor built `integral_parameter_classes` in 62.55 s. We did not separately profile
  those 3 candidate torsors, so we do not assert a measured cause for their higher
  per-build cost; it is a measured observation that per-build cost as well as build
  count varies with which candidate torsors are built (candidate reductions change
  the section matrix and base point entering the locus computation, which is a
  plausible hypothesis, not a measured decomposition).

So the explanation of `66.0 s → 1017.69 s` is: `66.0 s` was the wrong kernel-only locus
(1024 classes, no lift tests) on a quiet machine; `9fa28c1f51` made the locus correct
(131072 classes, 256 coset lift tests per torsor) at `424.5 s` quiet on the same 4 CPUs
(`6.4×`), and running that per-candidate-multiplied lift-test workload under multi-job
CPU contention on 4 CPUs produced `1017.69 s` at `7519715a51` (with four other container
jobs, byte-identical locus code to `9fa28c1f51`) and `770.73 s` at `c32f8c1374` in-test
(under three foreign jobs, load 7.5→2.5, with the 46.6 s set-materialization pass
already removed). `1017.69 s` is load- and candidate-multiplier-inflated `9fa28c1f51`
locus code, not a measurement of `c32f8c1374` alone.

### (d) Why `c32f8c1374` helped less, and what fixed the lift route

`c32f8c1374` (2026-11-11, "fix: The integral lift locus is the image of its cosets, never
a listed union (#286)") removed the `finite_ordered_set` hash pass over 131072 classes
by returning `Sets().image_set` over `passing_residues.product_with(kernel)`
(`sum_of` and inverse `pair_of`). The controlled same-window phase measurement in
`results/issue286-locus-index.md:42–54` (4 CPUs, load 14–19, three foreign jobs)
measured its exact effect directly:

| phase on one `T_Co` identity-marking torsor (load 14–19 window) | pristine `fd625409d5` | indexed (`c32f8c1374` shape) |
| --- | ---: | ---: |
| quotient, coordinates, Smith form | 2.61 s | 1.78 s |
| transvection-kernel enumeration (1024 classes) | 1.72 s | 1.85 s |
| representative lift tests (256 tested, 128 pass) | **213.92 s** | **235.79 s** |
| returned-set construction | **213.19 s** | **1.26 s** |

So `c32f8c1374` cut returned-set construction from 213.19 s to 1.26 s in that window,
while leaving the dominant 256 lift tests untouched (213.92 s vs 235.79 s under load
14–19; the quiet-machine record for the listed-union version was 36.2 s of lift tests
and 46.6 s of ordered-set hash pass). From `c32f8c1374`'s source:

- It kept **unchanged** the 256 per-coset `lifts_integrally` tests
  (`parameter = inclusion(quotient.preimage(residue)).underlying_element()`, then
  `parameterization(parameter).integral_restriction(source, target) is not None`),
  which still build and restrict full owned rational isometries per coset.
- It still built `transvection_kernel` as a tuple of 1024 classes via `parameter_class`
  and wrapped both `passing_residues` (128) and `kernel` (1024) in `finite_ordered_set`
  (so set-hashing of ~1152 elements remains; only the 131072-element hash pass is gone).
- Its `pair_of` inverse scans `for residue in passing:` (up to 128 subtractions and
  `shift in kernel` checks per inverse query), and the lazy `image_set` defers coset
  sums/lifts to consumption.

Removing the 131072-element ordered-set pass alone therefore could not bring a row that
spends its time building and restricting rational isometries per coset and per candidate
back to 66 s — consistent with our measured fixed `e_ep` locus build still costing
**62.55 s** at `c32f8c1374` (86.5 s was the profiled/recorded figure at `9fa28c1f51`,
and the profiled `7761145` row with `c32f8c1374`'s byte-identical `isotropic_lifts.py`
spent 85.0% of 636.82 s in `lifts_integrally`; §4).

The lift-route repair happened in stages on main:

1. **`8a65d8da7` (2026-11-12, the commit reviewed in comment `6814928136`).** Replaced
   `lifts_integrally`'s object-level transvection/composition/membership pipeline with
   the matrix product `T(f, s(a)) · B` using `Lattices.ParentMethods.eichler_transvection_matrix`
   and `rational_gram_matrix` (deciding the test by every matrix entry having
   denominator 1 and the integral matrix having determinant `±1`, with no isometry
   raised for the test itself — verified in `8a65d8da7`'s `lifts_integrally` body), and
   read each representative's parameter from its coordinates (`parameter_at(indices)`
   computing `V u` directly) instead of `quotient.preimage(residue)`. Measured on the
   chat VM (load 3.6–5.5, 4 CPUs): one `T_Co` locus ~53 s → 13.89 s → 3.58 s; row 636.82 s
   (profiled at `7761145` with a 5 ms `sys._current_frames` sampler, §4) → 100.06 s
   unprofiled at `8a65d8da7`. On **this** machine with port `991b88b0` and no overlays we
   reproduce the lift-test gain in isolation: fixed `e_ep` locus **62.55 s → 3.22 s**
   (19.4× faster build of the exact same 131072 classes), and full lift-route public row
   **614.24 s → 130.48 s** despite `8a65d8da7` building 9 loci where `c32f8c1374` built 3
   (locus build sum 549.53 s → 59.21 s). With port `991b88b0` the remaining ~71.3 s of
   non-locus port machinery kept `8a65d8da7`'s public row above 66 s on this particular VM.
2. **Later main commits on the locus.** `8f6d5cfa7` (2026-11-15, "Drop the coordinate
   transvection and put the engine elements behind the boundary") and `4c92a4ad7` /
   `26a1ef905` (2026-11-19, #381) removed `eichler_transvection_matrix` and
   `rational_gram_matrix` and moved to pure-`QQ` coordinate arithmetic on the torsor in
   `isotropic_lifts.py`: `_integral_lift_frame` (cached per torsor) reads the rational
   Gram matrix, marked vector coordinates and `base_point()` image coordinates once;
   `_integral_lift(coordinates)` evaluates GHS §3.1 equation (4) on coordinate lists
   over `SageQQ` (`x = self._target_section(self._parameter_at(coordinates))` is the
   only owned-ring object built per representative), returns `None` at the first entry
   with denominator ≠ 1, and raises the rational isometry via
   `rational.Isom(rational)._isometry_from_column_matrix(...)` **only when every entry
   is integral** (then determinant is `±1` automatically because it is a rational
   isometry on a framing, so its inverse is integral too). In `_integral_parameter_cosets`
   (`isotropic_lifts.py:779–784` on `2aae4f84d`) `admitting` calls `self._integral_lift(coordinates)`
   on the 256 coset representatives; `integral_parameter_classes` then presents the locus
   as `Sets().image_set` over `passing.product_with(kernel)` (still with a `passing` scan
   in `pair_of`, and also as a subset of the torsor in `integral_members`). Result
   measured here on the fixed `e_ep` torsor: **131072 classes built in 2.23 s** (2.2291 s;
   repeat 2.1927 s), down from 62.55 s at `c32f8c1374` and only 2.4× slower than building
   the wrong 1024-class kernel alone (0.94 s) at `1988bea` — now computing the **correct**
   131072-class locus.

### (e) Why current main's public row is ~0.1 s: a proved transitivity theorem, zero loci

Even the repaired lift route still enters the port's candidate loop and builds lift
loci for candidate torsors. Commit **`36c1d779b`** (2026-11-25, "Use proven ambient
isotropic transitivity for scaled odd-rank unimodular forms") added a theorem route at
the start of `_isotropic_orbit_representatives` in
`src/sage_extensions/categories/isotropic_orbits.py` (for `rank == 1`, `flag=False`,
integer base ring `ZZ`, before the marking classifier and port candidate loop): if the
lattice has odd rank, nonzero form content `d` with `abs(det L) = d^rank`, and both
signature indices `≥ 2`, then the form divided by `d` is odd indefinite unimodular and
transitive on primitive isotropic vectors — each primitive isotropic vector splits an
integral hyperbolic plane whose odd indefinite unimodular complement is determined by
its signature (**Peters–Sterk, Symmetric and Quadratic Forms, Theorem 2.3.1**; proved
in research `e2700d15` and cited in the method docstring). Scaling the form by `d`
does not change `O(L)` or its orbits.

`T_Co` satisfies every guard, checked on `NamedLattices.Tco`:

- `module_rank() = 11` (odd), base ring `ZZ`;
- `form_content() = 2` (`d = 2 ≠ 0`), `determinant() = -2048`, and `abs(det) = 2048 = 2^11 = d^rank`;
- `signature_pair()` is `(2, 9)` (both indices ≥ 2).

So current main picks a primitive isotropic vector (an isotropic module generator if
one has `q = 0`, else `lattice.isotropic_vector()`), checks `is_primitive()` and `q = 0`,
and returns the primitive isotropic line directly. Our diagnostic wrapper measured
**`IPC_N_CALLS = 0`**: the public row on current main never calls
`integral_parameter_classes` and never enters the port's per-candidate lift-locus loop.
It returns the same single primitive isotropic line orbit in 0.0885 s in a plain session
(0.1045–0.1106 s instrumented, 0.2568 s under 4-process CPU contention). The
`tests/lattices/test_the_ambient_line_orbit_of_a_scaled_odd_rank_unimodular_lattice.sage`
tests pin this theorem route.

## 3. Owner hygiene on citations (comment `6814928136`)

Owner comment `6814928136` asked (paraphrased only to avoid re-introducing the literal
directory path into grep output): the docstring's citation of an agent note under the
`notes` topic directory (`notes/` + `topics/`) is deleted, and the GHS citation stays.
The verbatim comment is on issue #361 as comment `6814928136`; the literal path prefix
is deliberately not written out in this file so a repository grep for it is empty.

- On current main's `src/` there is **no** citation to that agent-note directory:
  `git grep` for that directory prefix on `origin/main` matched **only** line 67 of
  `results/issue361-the-lift-test-without-the-lift.md` (the citation spanning lines
  66–67 of the pre-edit file) and nothing in `src/`.
  `Lattices.ParentMethods.eichler_transvection` (`lattices.py`) cites
  Gritsenko–Hulek–Sankaran, *Abelianisation of orthogonal groups and the fundamental
  group of modular varieties*, arXiv:0810.1614, section 3.1, equation (4), printed p. 8
  directly; `_integral_lift` and `_integral_parameter_cosets` (`isotropic_lifts.py`)
  cite the same paper's §3.1 equations (4)–(5) (and equation (10) in `_integral_parameter_cosets`
  and the module docstring). `eichler_transvection_matrix` — one of the two docstrings
  at `8a65d8da7` that cited the agent note
  `reflective-two-elementary-lattices.md` — was removed on main in `8f6d5cfa7` and
  superseded by `_integral_lift`, whose docstring carries the GHS `arXiv:0810.1614`
  §3.1 equation (4) citation directly.
- In this results file the pre-edit bullet cited "Dawes, section 2 equation (7), as
  transcribed in" that agent note followed by Gritsenko–Hulek–Sankaran,
  `arXiv:0810.1614`, section 3.1, (4)–(5). The agent-note transcription and path are
  **deleted** below (§4), keeping the GHS citation `arXiv:0810.1614` §3.1 equations
  (4)–(5) (and (10) for integrality on an even lattice). The published Dawes reference
  in `eichler_transvection_half_vector` (`lattices.py`) cites the Dawes paper directly,
  not an agent note, and is untouched.

## 4. Historical record at `8a65d8da7` (preserved from the original #361 write-up)

This section preserves the measurements and reasoning committed at `8a65d8da7` and
already on `origin/main`, relabelled in past tense and with the agent-note citation
removed, so they are not mistaken for the implementation on today's main
(`eichler_transvection_matrix` no longer exists on main; see §2(d)(2)).

At `main` `7761145` (before `8a65d8da7`), the profiled row `NamedLattices.Tco.Aut()
.isotropic_orbit_representatives(1)` spent 92.8% of its 636.82 s inside
`isotropic_lifts.integral_parameter_classes`, 85.0% in the per-coset lift test
`lifts_integrally` that `9fa28c1f51` introduced — 78.1% of the row inside
`parameterization`'s forward map, split into the transvection (35.3%), the torsor's
membership check of the composed lift (39.0%) and `integral_restriction` (7.4%).

### The step, and the commit that made it slow (at `7761145`)

The row, one profiled run on `7761145` (5 ms sampler, `sys._current_frames`, load
average 3.6–5.5 on 4 CPUs with foreign jobs — a **profiled** time on a loaded chat VM,
not comparable to the unprofiled times in §1 without that qualification): 636.82 s,
57895 samples, 1 representative.

| inclusive | time | share | frame |
| --- | ---: | ---: | --- |
| row | 636.8 s | 100% | `LatticeIsomorphisms.isotropic_orbit_representatives` (`lattice_morphisms.py:4907`) |
| `integral_members` | 591.2 s | 92.8% | `isotropic_lifts.py:278` |
| `_integral_lift_locus` | 586.7 s | 92.1% | `isotropic_lifts.py:234` |
| `integral_parameter_classes` | 581.1 s | 91.3% | `isotropic_lifts.py:586` |
| **`lifts_integrally`** | **541.1 s** | **85.0%** | **`isotropic_lifts.py:584`** |
| `parameterization`'s forward map | 497.5 s | 78.1% | `isotropic_lifts.py:193` |
| the torsor's membership check | 248.3 s | 39.0% | `set_categories.py:4437 __contains__` via `g_sets.py:2008`, `framed_free_modules.py:103`, `module_morphisms.py:1126` |
| `eichler_transvection` | 224.6 s | 35.3% | `lattices.py:8332` |
| `integral_restriction` | 46.9 s | 7.4% | `lattice_morphisms.py:1643` |
| module `preimage` | 33.2 s | 5.2% | inside `lifts_integrally` |

Leaf time was 51.5% in `ring_foundation.py` (owned ring element construction,
conversion and equality) and 15.3% in `sage/categories/category.py` (category
membership), which is what "build two isometries and check one belongs to the torsor"
costs when it is done once per class. One `T_Co` locus (131072 classes, 256 tested
cosets) was ~53 s of that profiled row.

`9fa28c1f51^` had **no** `lifts_integrally` at all — `9fa28c1f51` introduced the
per-coset lift test because the kernel it used before was wrong at divisibility 2.
`c32f8c1` then replaced the locus's listed union with the image of its factors but kept
the lift test.

### The `8a65d8da7` repair (superseded in implementation detail by #381, same formula)

At `8a65d8da7` it added on `Lattices.ParentMethods`, next to `eichler_transvection`:

- `eichler_transvection_matrix(isotropic, orthogonal)` — the same formula as a single
  matrix `T = 1 - E(A^t G) + A(E^t G) - ½q(a) E(E^t G)` in the selected basis, whose
  columns are the images of that basis;
- `rational_gram_matrix()` — the Gram matrix over `QQ`, cached as a datum of the lattice.

In `integral_parameter_classes` at `8a65d8da7`, `lifts_integrally` formed
`T(f, s(a)) · B` — the transvection's matrix times the base point's coordinate matrix
`B` (computed once per locus) — and checked that every matrix entry had denominator 1
and that the resulting integral matrix had determinant `±1`. The parameter of a class
was read off its coordinates (`parameter_at`) instead of `quotient.preimage`.

The mathematical statements it uses, with their sources:

- the transvection formula `E_{f,x}(y) = y + (b(y,x) - (q(x)/2) b(y,f)) f - b(y,f) x`
  and its composition/inverse law `E_{f,x} E_{f,y} = E_{f,x+y}`, `E_{f,x}^{-1} = E_{f,-x}`:
  Gritsenko–Hulek–Sankaran, *Abelianisation of orthogonal groups and the fundamental
  group of modular varieties*, arXiv:0810.1614, section 3.1, equations (4)–(5), printed
  pp. 8–9 (and equation (10), printed p. 9, for integrality when `f` and `x` lie in an
  even lattice) — the citation `eichler_transvection` and the module docstring carry
  today;
- the lift at a parameter is `phi(a) = t(f, s(a)) · base`: `parameterization`'s own
  definition (`isotropic_lifts.py`), which is where the formula is applied;
- a square integral matrix on a framing of the lattice coming from a rational isometry
  has an integral two-sided inverse: its determinant is `±1`, so its inverse is
  integral (and `isotropic_lifts._integral_lift` states this directly on main);
- the class's coordinates name a parameter of it: `parameter_class` / `coordinates_at`
  construction (`V u` for Smith coordinates `u`, `V` unimodular), so those coefficients
  give a parameter of that class, and `mP ⊆ K` is what makes any representative of a
  `K`-coset answer integrality alike (the method's coset argument).

### Measured at `8a65d8da7` (chat VM)

One `T_Co` locus (`integral_parameter_classes` of the identity-marking torsor at the
primitive isotropic vector `e_ep`, 131072 classes, 256 tested cosets), on the chat VM
of the `8a65d8da7` run:

| version | one locus |
| --- | ---: |
| `7761145`, from the row profile | ~53 s |
| after the transvection matrix, `preimage` still solved per class | 13.89 s |
| after the parameter read off its coordinates (`8a65d8da7`) | 3.58 s |

The controls of the locus test (`U + <2>`, `U + U + <2>`, `U(2) + <2>`,
`U(2) + U(2)`, `U(4) + <2>`) kept their cardinalities 2, 8, 2, 16, 4 and took
0.146 s, 0.185 s, 0.197 s, 0.159 s, 0.372 s; at these ranks the per-locus fixed cost
(the base point's coordinates, the Gram matrix) is larger than the per-class cost it
replaces, which is why the win appears only at `T_Co`'s rank and class count.

The row after the `8a65d8da7` repair: **100.06 s** on the loaded chat VM (load
3.6–5.5), returning the same one representative.

The exactness ground truth was the committed test, deciding the locus class by class
against the definitional lift on the small controls:
`tests/lattices/test_the_integral_lift_locus_is_a_union_of_transvection_cosets.sage`
— recorded at `8a65d8da7` as 6 passed in 177.94 s with the row test among them. On
current main that file has grown to 7 tests (one marked `hard_computation`), and all 7
pass today (§5).

The original `8a65d8da7` note also recorded that the remaining per-locus time after its
matrix repair was diffuse preamble plumbing rather than one dominant step (category
membership checks 5.8%, ring element construction 4.0%, `class_of`'s class arithmetic
10.0% of one locus).

## 5. What this issue does and does not claim

- The public row's returned orbit count and representative type are unchanged on
  current main: one orbit, whose representative is a primitive isotropic line
  (`q = 0`, `is_primitive()`, rank one). Both
  `tests/lattices/test_the_coble_lattice_line_orbit_call_returns.sage` (on the
  catalogue specimen `NamedLattices.Tco` and on the category-constructed formula)
  and `tests/lattices/test_the_ambient_line_orbit_of_a_scaled_odd_rank_unimodular_lattice.sage`
  assert `cardinality() == cardinal(1)` and the primitive isotropic line properties.
  The count 1 is fixed by theorem, not by a literature card: Peters--Sterk,
  *Symmetric and Quadratic Forms*, Theorem 2.3.1 gives one orbit of primitive
  isotropic vectors on the unimodular form divided by content `d = 2` (odd rank 11,
  `abs(det) = 2048 = 2^11`, signature `(2, 9)`), and scaling the form by `d` does
  not change `O(L)` (`isotropic_orbits._isotropic_orbit_representatives`, commit
  `36c1d779b`). The 2 classes on lattice-database card `6JRR` count
  `O(A_{T_Co}, q)`-orbits on the discriminant form, not `O(T_Co)`-orbits on lines.
- Two distinct mechanisms make current main fast, and they are never conflated in the
  numbers above: the public row on current main uses `36c1d779b`'s proved transitivity
  route (0 lift loci built, ~0.1 s here), while the general lift-locus route underneath
  it is itself exact and fast at `T_Co` scale (the full 131072-class locus built in
  2.23 s at `e_ep`), having replaced `9fa28c1f51`'s per-coset rational-isometry
  construction/membership pipeline and `quotient.preimage` with coordinate arithmetic
  over `QQ`. `lifts_integrally` as a separate closure no longer exists on current main;
  its coordinate successor `_integral_lift` carries the GHS `arXiv:0810.1614` §3.1
  equation (4) citation.

## 6. Landing re-verification

Re-verified on this landing commit before pushing to `main`:
- `NamedLattices.Tco.Aut().isotropic_orbit_representatives(1)` returns one rank-1
  primitive isotropic line (`q = 0`), with zero lift-locus builds, in well under the
  66 s target on 4 logical CPUs.
- `tests/lattices/test_the_coble_lattice_line_orbit_call_returns.sage` and
  `tests/lattices/test_the_ambient_line_orbit_of_a_scaled_odd_rank_unimodular_lattice.sage`
  pass (`pytest -q -p qc_sage_session`).
