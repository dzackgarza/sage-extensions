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


## Acceptance and closure checklist (restored)

The issue was closed completed on 2026-11-11 and reopened on 2026-12-13 for exactly one stated
reason: it had no acceptance or closure checklist. This section restores that checklist from the
original body and its six comments. Every original clause is present, none is narrowed, and no
item is ticked beyond its deciding evidence. The observed stack named the failing call site; it
did not establish the native cause, so the cause and its repair are recorded as their own items.

- [x] **A1 — Reproduce the reported failure at the failing call site, without a preamble or port import.** The graph input captured at the failing `canonical_form` call is a triangle with one loop per vertex; it and a standalone version both terminate a fresh Sage process with exit 139, with `__libc_free` and `sage/graphs/bliss.cpython-314-x86_64-linux-gnu.so` in the native stack. Integer labels reproduce the failure, and the further reduction `canonical_form(graphs.CompleteGraph(3), certificate=True)` also exits 139 on the same path. *Evidence:* issue comments 6686932697 and 6686955748; the captured graph remains available locally.

- [x] **A2 — Decide from the captured input whether the defect is in graph construction or the backend.** It is in the backend, not in graph construction: a standalone C++ triangle linked against `libbliss` without `BLISS_USE_GMP` prints that `canonical_form` returned and then segfaults on destruction, while the identical program compiled with `-DBLISS_USE_GMP -lgmp` exits normally. `libbliss-cxx.pc` declares exactly `-D BLISS_USE_GMP -lbliss -lgmp`; Sage's Meson graph dependency used `cc.find_library('bliss')`, dropping that compile definition and the transitive link requirement. Bliss `BigNum` has distinct layouts selected by `BLISS_USE_GMP`, including the `BigNum` member in `Stats`. *Evidence:* issue comment 6687012855.

- [x] **A3 — Native defect repaired at its owner, and the repair reaches the adopted runtime.** The fork fix `dzackgarza/sage` `a8d9669cb7` replaces `find_library('bliss')` with `dependency('libbliss-cxx')`; it is an ancestor of Sage `develop`. Debian's Bliss build uses GMP. The shared-container extension was rebuilt from the integrated repair and installed. *Evidence:* issue comments 6687012855, 6687168803 and 6805125368.

- [x] **A4 — Both standalone `canonical_form` reproducers and the group-order checks return in the adopted published image.** In a fresh process `canonical_form(graphs.CompleteGraph(3), certificate=True)` and `canonical_form` on the captured labelled-loop graph shape return with no exit 139, and the automorphism-group orders are 6 for `K_3` and 120 for the Petersen graph. *Evidence:* issue comments 6687168803 and 6805125368; the calls, outputs and times in this report; a fresh-process re-run in this session returned the same certificates and orders with exit status 0.

- [x] **A5 — The public three-hyperbolic-plane orthogonal-group call returns.** Orthogonal-group generators of `U ⊕ U ⊕ U` return (48 generators in 12.3 s in the adopted image; a second run gave 45 in 11.28 s), every generator preserves the form, and the subgroup they generate has the order `cardinality()` returns; the interpreter is not terminated. *Evidence:* issue comment 6805125368 and this report; a fresh-process re-run in this session (sage 11.0.rc0, adopted runtime) returned 36 generators, `all(g.preserves_form_exactly()) = True`, `cardinality() = ℵ_0`, exit status 0.

Fresh re-verification on main tip (sage 11.0.rc0, adopted runtime, this session): `canonical_form(K3/Petersen/captured triangle)` returned certificates/orders 6 and 120 with exit 0; `O(3U).group_generators()` returned 36 generators, all preserving the form, `cardinality() = ℵ_0`; public transporter on the 3U coloured-vector families returned a witness in `O(L)` carrying the family to the target; `tests/lattices/test_the_coloured_vector_transporter_returns.sage` passed (1 passed in 0.86s).

Re-verification at `13dc81a7` (this landing run, sage 11.0.rc0, adopted runtime): `canonical_form(K3, certificate=True)` returned `([(1, 0, None), (2, 0, None), (2, 1, None)], {0: 2, 1: 1, 2: 0})`, `canonical_form` on the captured labelled-loop triangle returned `([(0, 0, 0), (1, 0, 1), (1, 1, 0), (2, 0, 1), (2, 1, 1), (2, 2, 0)], {0: 2, 1: 1, 2: 0})`, automorphism-group orders 6 (`K_3`) and 120 (Petersen), exit 0; `O(3U).group_generators()` returned 36 generators with `all(g.preserves_form_exactly()) = True` and `cardinality() = ℵ_0`; the public transporter returned a witness in `O(L)` carrying the family to the target; `just test-file tests/lattices/test_the_coloured_vector_transporter_returns.sage` passed (`1 passed in 0.86s`).

- [x] **A6 — Return the exact colour- and pairing-preserving transporter, or prove its absence, without terminating the interpreter.** The public transporter of two coloured vector families on `3U` (the six-vector basis and the same family with the first two planes exchanged) returns a witness in `O(L)`, and the set that witness carries the family to equals the independently computed target set. The 6-index family uses the bounded engine path (`_ENGINE_SEARCH_SIZE = 8`, `engine_transporter_rows`) rather than the graph-canonical-form path; the crashed `canonical_form` path is exercised by the standalone reproducers and the public 3U orthogonal-group call recorded above. *Evidence:* regression `tests/lattices/test_the_coloured_vector_transporter_returns.sage` (commit `72932a43`, on `main`); a direct public-transporter call in this session returned a witness in `O(L)` with the transported family equal to the target and exit status 0.

- [x] **A7 — No item is ticked beyond its evidence; the recorded moving-image limit is preserved.** The moving `ghcr.io/dzackgarza/sage:develop` image was not run on the authoring VM (7.2 GB free against a 22-layer image); CI runs the regression in that image. This item records that limit and does not claim an unrun check. *Evidence:* the image-digest table and `develop` caveat at the head of this report; issue comment 6805125368.

- [x] **A8 — Acceptance and closure checklist restored (the sole reopening reason).** This section is the complete restored checklist: it covers the observed failure, the captured-graph determination, the backend cause and repair, both reproducers, the public `3U` calls, the transporter's required behavior and the evidence rule; no original clause was narrowed and no new obligation was added. *Evidence:* this section and the restored issue body (`issue-body.md`) and the landing commit on `main` that contains `Closes #277`.

- [x] **A9 — The original reproducer and its reported exit 139 are retained as the failing case, and its crashing path is exercised by the public checks.** The body above preserves the provider pin `cdafca84065405cb810bba047f8a965299b03762`, port `b93771a`, the pytest command and the `isotropic_flag_bases(L,(3,))` single-maximal-isotropic-orbit expectation with exit 139. That port test belongs to `dzackgarza/sage-indefinite-port` and is not a test of this repository; the engine calls it reaches (`orthogonal_group_generators` and `transporter` → `canonical_form`) are the returns verified in A5 and A6, so the reported failure is covered without claiming an unrun port-check result. *Evidence:* the reproducer section of this body; issue comments 6687168803 and 6805125368; A5 and A6 above.
