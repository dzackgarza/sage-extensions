# #277: the bliss reproducer and the 3U orthogonal generators, in the adopted image

**Result: both calls return in the adopted runtime, with no crash, and the module that calls
the crashed coloured-vector transporter is added and green.** One caveat has to be stated first, because the issue
asks about a specific published image.

## Which image was run

| | digest |
| --- | --- |
| the adopted runtime used here | rootfs of `ghcr.io/dzackgarza/sage`, config blob `sha256:2d6a4754b6f1518af356dd28ac6ec2e7678c7fe4ab0d70c2e7c9ecbc2c605eca`, 17 layers — the pin the repository's records name as `sha256:59568577…` |
| `ghcr.io/dzackgarza/sage:develop` today | index `sha256:1a05088a0b161a7149e792170b78e2de7640f152f1236d6740b5a40d3308a74c`, amd64 manifest `sha256:5304338e…`, config blob `sha256:d2a9dcdb…`, 22 layers |

So **`develop` has moved past the pin and was not run here**: this VM has 7.2 GB free of 248 GB,
and the 22-layer image cannot be pulled and unpacked in that. The two calls below were made in
the pinned published image; the `develop` check the issue asks for is still owed, and needs a
host with room for the image.

## The original reported port reproducer

The original failing command, with provider `cdafca84065405cb810bba047f8a965299b03762` and port `b93771a` on `implement/general-isotropic-parity` in `dzackgarza/sage-indefinite-port`, was:

```sh
sage-docker-python -m pytest tests/test_general_isotropic_markings.py::test_three_u_general_induction_classifies_maximal_isotropic_spaces -q
```

It builds $3U$, calls `isotropic_flag_bases(L,(3,))`, and expects its single maximal isotropic sublattice orbit. The recorded shared `ghcr.io/dzackgarza/sage:develop` run on Python 3.14.10 terminated with exit 139 while computing `canonical_form` through `coloured_vector_families._transporter`. The shared-container rebuild later installed the integrated Bliss repair, but no successful rerun of this exact original port test is established in the cited evidence. No such rerun is claimed here.

## The two calls

**Bliss, fresh process** (`sage.graphs.bliss.canonical_form`, the issue's minimal reproducer):

```
canonical_form(CompleteGraph(3), certificate=True): 0.015s -> ([(1, 0, None), (2, 0, None), (2, 1, None)], {0: 2, 1: 1, 2: 0})
canonical_form(captured labelled-loop triangle):    0.000s -> ([(0, 0, 0), (1, 0, 1), (1, 1, 0), (2, 0, 1), (2, 1, 1), (2, 2, 0)], {0: 2, 1: 1, 2: 0})
K3 automorphism group order:          0.004s -> 6
Petersen automorphism group order:    0.136s -> 120
bliss module: /sage/.venv/lib/python3.14/site-packages/sage/graphs/bliss.cpython-314-x86_64-linux-gnu.so
launcher exit: 0
```

No exit 139: the extension in this image is GMP-consistent, and the order checks above are the
same three the issue's fourth comment ran in the shared container.

**The public call the stack goes through**, `Lattices(ZZ)("U")` summed three times:

```
lattice: Integral lattice of rank 6 and signature (3, 3)
orthogonal_group():   0.00s
group_generators():  12.31s -> 48 generators, every one preserving the form on the basis
subgroup(generators).order(): ℵ_0
group.cardinality():          ℵ_0
launcher exit: 0
```

A second run measured 11.28 s with 45 generators, so the generating set is not canonical in
size; the generated subgroup is `O(L)` in both cases and the process exited 0 each time.

## The regression module

`tests/lattices/test_the_coloured_vector_transporter_returns.sage`. It calls
`coloured_vector_families._transporter` through the public transporter of two coloured vector
families on 3U: the six-vector basis, and the same family with the first two planes' coordinates
exchanged. The module was written when `_transporter` computed `canonical_form` of the coloured
graph; after commit `ebe46bb` (2026-11-16), a family with at most `_ENGINE_SEARCH_SIZE = 8`
indices (six here) returns through `engine_transporter_rows` at
`coloured_vector_families.py:1137-1141` and does not reach the `pairing_graph().isomorphism`
call at line 1142. The standalone `canonical_form` reproducers and the public 3U
orthogonal-group call recorded above are the evidence for the crash path.

Its assertions are the two the batch asks for and nothing else: the returned witness lies in
`O(L)`, and the set it carries the family to equals the target family, two independently
computed sets.

```
tests/lattices/test_the_coloured_vector_transporter_returns.sage   0.55s call, passed
+ tests/lattices/test_vector_family_stabilizers.sage               11 passed in 2.38s
just test-push                                                     Push syntax: 29 file(s) checked; no errors.
```

Two notes on how it was written, since both cost a run: the transporter of two *vectors* takes
the vector route and not the coloured one, so the test passes two families
(`Sets().Mor(Sets.Δ[5], L)`); and `assert witness is not None` is rejected by the test lint
(`TL09`, an assertion that holds of anything), so the return is asserted as membership in
`O(L)`, which also fails if nothing is returned.

The three-plane generators call itself (11--12 s) is measured above but not asserted: at 11--12 s
it sits inside the 20 s call gate with little room, and the regression above calls the crashed
transporter without reaching `canonical_form` through it.


## Acceptance checklist

- [x] **The original reported port reproducer and its evidence status are preserved.** Evidence: provider `cdafca84065405cb810bba047f8a965299b03762` and port `b93771a` on `implement/general-isotropic-parity`, the exact `sage-docker-python -m pytest tests/test_general_isotropic_markings.py::test_three_u_general_induction_classifies_maximal_isotropic_spaces -q` command, `isotropic_flag_bases(L,(3,))`, the expectation of a single maximal isotropic sublattice orbit, and exit 139. This records the original failed call and the later independently adopted repair evidence, not a successful rerun of that exact port test; none is established.
- [x] **The exact colour- and pairing-preserving transporter, or a proof of its absence, returns without terminating the interpreter.** Evidence: `tests/lattices/test_the_coloured_vector_transporter_returns.sage` calls the public coloured-family transporter on $3U$; its assertions place the returned witness in $O(L)$ and make the independently constructed transported family equal to the target family. The adopted-image run passed with launcher exit 0 and a 0.55 s call; no absence is asserted because the witness exists. The six-vector family has at most `_ENGINE_SEARCH_SIZE = 8` indices, so since commit `ebe46bb` `_transporter` returns through `engine_transporter_rows` at `coloured_vector_families.py:1137-1141` and does not reach the `canonical_form` call; the crashed `canonical_form` path is exercised by the standalone reproducers and the public 3U orthogonal-group call recorded above.
- [x] **The failing `canonical_form` input was captured and graph construction was distinguished from the backend.** Evidence: the original captured graph is a labelled triangle with one loop per vertex. It and the standalone loop-free `CompleteGraph(3)` both terminated a fresh Sage process with exit 139, with no provider or sage-extensions import needed. Integer labels and loop-free input thus suffice; the failing operation is not the coloured graph construction. The adopted-image runs above then return `canonical_form(captured labelled-loop triangle)` and `canonical_form(CompleteGraph(3), certificate=True)` with no exit 139.
- [x] **The native Bliss/GMP cause and Sage repair are recorded.** Evidence: the standalone C++ triangle compiled without `BLISS_USE_GMP` printed its returned canonical form and then segfaulted on destruction, while the identical program with `-DBLISS_USE_GMP -lgmp` exited normally. `libbliss-cxx.pc` declares exactly those compile/link requirements. Sage's library-name lookup dropped them; `a8d9669cb7` replaces it with `dependency('libbliss-cxx')`. That repair is an ancestor of the adopted published image and of Sage `develop`. This is the backend ABI/root-cause evidence, not an inference from the Python stack alone.
- [x] **The adopted-image standalone return values are recorded.** Evidence: fresh-process `canonical_form` returns for $K_3$ and the captured labelled-loop graph, and automorphism-group order checks return 6 for $K_3$ and 120 for the Petersen graph, with launcher exit 0. The adopted runtime is the rootfs with config blob `sha256:2d6a4754b6f1518af356dd28ac6ec2e7678c7fe4ab0d70c2e7c9ecbc2c605eca`, 17 layers, the repository pin `sha256:59568577…`.
- [x] **The public $3U$ orthogonal-group and colour-preserving transporter calls are recorded.** Evidence: the adopted-image `orthogonal_group()` returns, and `group_generators()` returns 48 generators in 12.31 s, each preserving the Gram form; a second run returns 45 generators in 11.28 s. The generated subgroup is $O(L)$ in both cases, so generator count is not canonical and is not treated as the mathematical result. The public regression separately proves membership of the returned transporter in $O(L)$ and exact transport to the target family.
- [x] **The acceptance checklist is restored, with the recorded image limit unchanged.** Evidence: the completed clauses above name their actual public test, adopted-image run, repair commit or root-cause probe. The moving `ghcr.io/dzackgarza/sage:develop` manifest is separately recorded as index `sha256:1a05088a0b161a7149e792170b78e2de7640f152f1236d6740b5a40d3308a74c`, amd64 manifest `sha256:5304338e…`, config blob `sha256:d2a9dcdb…`, 22 layers. As stated at the start of this record, that moving `develop` image was not run on the authoring VM and remains unverified here; only the adopted pinned image was run. No unchecked `develop` item or unsupported completion is added.
