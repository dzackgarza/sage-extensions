# Feature Specification: Development feedback loop

**Feature Branch**: `000-feedback-loop`
**Created**: 2026-12-12
**Status**: Draft (records the measured current state; unmet requirements are marked)
**Input**: Global Spec Kit constitution defaults (feedback-loop spec, test tiers,
feedback cadence, timing history) applied to this repository's `justfile`,
`pyproject.toml`, `sage_extensions.testing` plugins, CONTRIBUTING.md `ENV-03`
and workflows.

This is the one specification of how a change to sage-extensions is exercised
while it is being made, and the only one that states timing.

## Current state (measured at cad9a4b)

| Recipe | Visibility | What it runs |
| --- | --- | --- |
| `test-file file case=""` | public | central `sage.just test-file`: one `.py`/`.sage` file or case under Sage's Python, `timeout --kill-after=5s 60s` |
| `test *args` | private | pytest under Sage's Python with the `qc_sage_session` plugin; the whole suite or the named tests |
| `test-commit` | private | central `sage.just test-commit`: syntax checks of staged files |
| `test-push` | private | central `sage.just test-push`: syntax checks of outgoing files, no full-tree scan |
| `test-ci` | private | `ci-triage.py sage` with the repository's `tensor-boundary` detector (OWN-24) as a caller check; nonblocking findings/burndown report |
| `ambient` | private | the same with `--tier ambient` |
| `test-lint`, `coverage*`, `readme`, `category-graph*`, `category-constructions`, `test-universe`, `enriques-card-rows` | private | diagnostics and generators |

`pyproject.toml` `addopts` load three plugins on every pytest run:
`suite_budget` (call-phase ceiling `time_gate_call_ceiling` 20 s per test,
collection 6 s and session import 3 s for the whole default tree; a run over a
ceiling is red at session finish and still runs every selected test;
`--no-time-gates` lifts only the red result), `test_lint` (the collected-test
standard) and `timing_record`; `--timeout=60 --timeout-method=signal` bounds
any one test.

Workflows: `development.yml` runs the central `test-ci` tier on every push,
without an enforcement level, so its findings form a report and do not fail
the run; `readme.yml` runs the README example on every push; `ambient.yml`
runs the scheduled audit daily at 07:00 UTC; the row computations
(`coble-*`, `enriques-*`, `isotropic-reduction-image-tests`,
`research-388-acceptance`, `research-564-sage-image`, `smooth-kernel-606`,
`zero-lattice-625`) run on manual dispatch or their own schedules, outside the
development loop. `hard-computations.yml` runs the tests marked
`hard_computation` every night: they are long computations, and the `addopts`
marker expression leaves them out of every other run. A push decides a claim
on its smallest nontrivial case, because a long push test delays every later
fix; the mark's `push_case` names that case.

## User Scenarios & Testing

### User Story 1 - Exercise one construction while editing (Priority: P1)

A contributor changing one construction runs the file that covers it under
Sage's Python and gets a pass/fail answer, the per-test durations and a kept
timing record.

**Independent Test**: `just test-file tests/test_finite_cosets.py` runs one
file within the 60 s bound.

**Acceptance Scenarios**:

1. **Given** the shared Sage environment, **When** the contributor runs
   `just test-file <file> [case]`, **Then** only that file or case runs.
2. **Given** a test whose call phase exceeds 20 s, **When** it runs, **Then**
   the run is red and names the test, and the remaining selected tests still
   run.
3. **Given** a test that blocks, **When** it passes 60 s, **Then**
   pytest-timeout kills it and dumps the stack of every thread.

### User Story 2 - Hooks gate only what is leaving (Priority: P1)

**Independent Test**: stage a Python file with a syntax error and run
`just test-commit`; the commit tier rejects it naming the file.

### User Story 3 - The complete suite runs at a declared boundary (Priority: P1)

**Independent Test**: push a commit to `main` that breaks a test; the
`Development diagnostics` run on that commit fails.

## Requirements

- **FR-001**: A public focused recipe MUST run one file or case through the
  shared Sage focused runner within its 60 s bound. *Current state: met
  (`test-file`).*
- **FR-002**: Every test MUST run under the per-test call ceiling and the
  60 s hang bound, and the selection-invariant ceilings MUST NOT be changed
  from the command line for repository tests. *Current state: met
  (`suite_budget`, pytest-timeout).*
- **FR-003**: `test-commit` and `test-push` MUST check only staged and
  outgoing files and MUST NOT run the suite. *Current state: met.*
- **FR-004**: Long row computations MUST stay out of the focused, hook and
  push tiers. *Current state: met; they run in their own workflows.*
- **FR-005**: The complete suite MUST run at a declared CI boundary for every
  change to `main` and a regression MUST fail that run. *Current state:
  partly met. `development.yml` runs `test-ci` on every push, but with no
  enforcement level, so a failing test is reported in the findings and does
  not fail the run.*
- **FR-006**: Every test run and every long computation MUST keep its timing
  record (CONTRIBUTING.md `ENV-03`). *Current state: met; records are kept in
  `.timings/` at the checkout root, which is untracked.*
- **FR-007**: Timing history MUST be kept where the global default says it
  ships with the repository. *Current state: not met; `ENV-03` keeps it
  untracked. The conflict between the global default and the repository and
  central implementations is
  [dzackgarza/ai#84](https://github.com/dzackgarza/ai/issues/84).*

## Success Criteria

- **SC-001**: Any one test file or case runs with a single public command
  within 60 s.
- **SC-002**: No hook runs the suite.
- **SC-003**: A regression pushed to `main` fails a workflow run (not met
  while FR-005 is only partly met).

## Assumptions

- The ceilings are the measurements recorded in
  `src/sage_extensions/testing/suite_budget.py` at `1e36cc7e03`; an isolated
  probe may set its own ceilings in its own ini file.
