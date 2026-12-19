# Quickstart validation: discriminant sequence allocation completion

## 1. Re-run the unchanged public mathematical regression

Use the repository's focused Sage `test-file` recipe at the reviewed revision:

```sh
just test-file tests/lattices/test_the_discriminant_sequence_of_an_indefinite_lattice.sage
```

Expected result: all four existing public tests pass. They cover trivial discriminant data and infinite kernel cardinality on `U + U`, the finite integer kernel on `<2>`, and the finite-indefinite hyperbolic plane `U`. The test file and mathematical implementation are unchanged by this planning repair. If the preparser wrapper cannot collect in a harness, use direct original public calls and record that limit rather than claiming a wrapper failure is a product failure.

## 2. Verify Authority discovery and ordinary re-evaluation

At the published planning revision, enumerate `specs/*/spec.md` and inspect their `Authority:` lines. Exactly `specs/590-discriminant-sequence/spec.md` links #309. Run no custom override. On the next ordinary cycle, inspect the fresh allocator result for its actual next-open or no-open work: it either binds the real next assignment or reports the actual remaining missing input. Do not paste a ready result from this guide or fabricate a #309-specific verdict for closed #309.

## 3. Verify the delivered acceptance record

Compare issue #309 and `results/issue309-acceptance.md` with the original objective and reopening correction. Confirm that the trivial infinite case, both finite controls, historical red/green public evidence and the checklist clause all appear; each tick cites its actual test/run/commit and no unfinished item is ticked. No new durable record, second issue write or close is requested because the acceptance evidence is already published at the starting revision.
