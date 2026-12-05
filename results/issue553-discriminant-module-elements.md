# Issue 553: complete discriminant-module acceptance

## Revisions and scope

The starting revision was `8ffcc3f08d3d198ea80398e212ea468aef5f7435`. The red coverage proof is `82ee7ded4daaadc50031688dc5bf2d77ea2a8bcd`. The completed test is `e16db02a53f16a14558fd92fc65d8860602c3fa2`. The green run's HEAD was `82ee7ded4daaadc50031688dc5bf2d77ea2a8bcd` with the completed test in the working tree; that exact test content was then committed as `e16db02a53f16a14558fd92fc65d8860602c3fa2`. The native `.timings/` filenames therefore carry the `82ee7ded4daa` prefix. No file under `src/` changed. In particular, the enumerator and generator criterion accepted at `2e2fa8b865e4bbd7cc761f7db3e1b642e18c78fe` were preserved.

The acceptance file is `tests/forms/test_discriminant_module_elements.sage`. The specimens are `L_k = <2> + U(2)^k` for `k = 2, 4`. The expected module order is computed independently as `abs(det(Gram(L_k)))`. `elements()` must return that many distinct points and that many points on complete iteration. The finite ordered set rejects duplicate points.

For every candidate `c`, the test evaluates `candidate.is_characteristic()` and immediately compares it with the independent definition:

```
all(q(a) - b(a, c) in ZZ for a in A_Lk)
```

`q(a)` is evaluated once per `a` and reused across candidates. The expected answers are not obtained from the generator criterion and are not accumulated as a generated list of booleans. The helper increments its comparison count only after a public decision and its independent definition comparison have both occurred.

## Complete comparisons

| k | det-derived cardinality | Public decisions compared with q/b | Characteristic classes by the definition |
|---:|---:|---:|---:|
| 2 | 32 | 32 | 1 |
| 4 | 512 | 512 | 1 |
| total | 544 | 544 | 2 |

The pre-repair rank-four specimen compared only zero, nine generators, and their 36 pairwise sums: 46 of 512 classes, omitting 466 decisions. The red log fails only the new completeness assertion, after those 46 comparisons pass:

```
AssertionError: compared 46 of 512 classes
1 failed, 5 passed in 18.17s
FOCUSED_EXIT=1 FOCUSED_WALL_SECONDS=20.058940
```

The previously verified non-integral-`2b` specimens `<4>`, `[[2, 1], [1, 2]]`, and `<2> + <6>` remain in the file and passed in both recorded runs.

## Measured first-call enumeration times

These are one focused measurement on each named specimen, not an asymptotic complexity estimate and not a timing assertion.

| k | Classes | `elements()` wall time (s) | Wall time per element (s) | Wall time per element (ms) |
|---:|---:|---:|---:|---:|
| 2 | 32 | 0.03170943260192871 | 0.0009909197688102722 | 0.9909197688102722 |
| 4 | 512 | 0.49504685401916504 | 0.0009668883867561817 | 0.9668883867561817 |

The final focused run collected six tests and exited 0:

```
6 passed in 20.05s
FOCUSED_EXIT=0 FOCUSED_WALL_SECONDS=21.929773
```

The complete comparison test took 16.73 s; the enumeration test took 0.70 s in pytest's duration report. No full suite was run.

## Commands and native evidence

Both runs used the pinned Sage image, with the isolated clone bound at `/repo` and `/repo/src` on `PYTHONPATH`. `C` names that clone and `P` names the external evidence directory. The red command was:

```sh
cd "$HOME/sage-image"
EXTRA_BINDS="$C:/repo $P:/probe $HOME/ai-review-ci:/ci" ./run.sh --chdir /repo -- /bin/sh -c '
  export PYTHONPATH=/probe/qc-deps:/ci/tool-artifacts/pytest_plugins:/repo/src:/repo
  exec /sage/.venv/bin/python -u -m pytest -p qc_sage_session \
    -vv -s --tb=long --durations=0 --timeout=60 \
    --junitxml=/probe/red.xml tests/forms/test_discriminant_module_elements.sage
'
```

The final green command used the same focused selector and added `-o junit_family=xunit1` so that pytest admitted the numeric `record_property` measurements without a dialect warning:

```sh
cd "$HOME/sage-image"
EXTRA_BINDS="$C:/repo $P:/probe $HOME/ai-review-ci:/ci" ./run.sh --chdir /repo -- /bin/sh -c '
  export PYTHONPATH=/probe/qc-deps:/ci/tool-artifacts/pytest_plugins:/repo/src:/repo
  exec /sage/.venv/bin/python -u -m pytest -p qc_sage_session \
    -o junit_family=xunit1 -vv -s --tb=long --durations=0 --timeout=60 \
    --junitxml=/probe/green.xml tests/forms/test_discriminant_module_elements.sage
'
```

The complete stdout/stderr streams and native JUnit files accompany this record:

- `issue553-discriminant-module-elements-red.log`
- `issue553-discriminant-module-elements-red.xml`
- `issue553-discriminant-module-elements-green.log`
- `issue553-discriminant-module-elements-green.xml`

The final JUnit report records `tests=6`, `failures=0`, `errors=0`, `skipped=0`, `time=20.051`, and all twelve cardinality, comparison, and timing properties quoted above.
