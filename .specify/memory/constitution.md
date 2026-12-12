# sage-extensions constitution

The existing repository governing sources are [AGENTS.md](../../AGENTS.md), [CONTRIBUTING.md](../../CONTRIBUTING.md), [README.md](../../README.md). Preserve their requirements and the original mathematical and technical acceptance criteria.

Every authorized work unit follows the [shared native Spec Kit workflow](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md). The global policy supplies the common constitution defaults and required contribution alignment; the existing repository-specific rules govern the substantive work. The owning issue and its existing feature artifacts retain requirements, dependencies, proofs, tests and delivery evidence. No local copy of the global workflow or Frontier extension is required.

## Where the principles are stated

This constitution does not restate the repository's policies; it names where each binding rule is stated. Each source below is enforceable by its codes.

| Rule | Stated in |
| --- | --- |
| Preamble design philosophy and architecture specification, including the ownership codes `OWN-*` | [CONTRIBUTING.md](../../CONTRIBUTING.md#preamble-design-philosophy) |
| Corrective implementation style guide `STY-*` | [CONTRIBUTING.md, Corrective implementation style guide](../../CONTRIBUTING.md#corrective-implementation-style-guide-sty-) |
| The other code families catalogued in CONTRIBUTING.md (`CAT-*`, `ARC-*`, `LEX-*`, `CON-*`, `API-*`, `FSA-*`, `ENG-*`, `DEF-*`, `BND-*`, `SET-*`, `ENV-*`, `BRG-*`), including `ENV-03` on timing records | [CONTRIBUTING.md](../../CONTRIBUTING.md) |
| Always-on agent rules: construction and engine boundaries, formalization-corpus search, performance claims, the preamble as a universe over Sage, missing foundations, category declaration, Sage API discipline, Python/Sage research code style | [AGENTS.md](../../AGENTS.md) and [docs/agents/](../../docs/agents/) |
| Open work, its order and acceptance | the repository's issues and each issue's feature artifacts under `specs/` |

## Engineering defaults particular to this repository

### E1. Test tiers

The focused tier is the central Sage `test-file` recipe; the commit and push tiers are the central syntax checks; `test-ci` runs the suite and the repository's tensor-boundary detector on every push; per-test ceilings and the 60 s hang bound are enforced by the `sage_extensions.testing` plugins that `pyproject.toml` loads.

### E2. Feedback loop

The development feedback loop, its current state and its unmet requirements are specified in [specs/000-feedback-loop/spec.md](../../specs/000-feedback-loop/spec.md).

## Governance

An amendment names the source it follows from and updates the version and date.

**Version**: 1.0.0 | **Ratified**: 2026-12-12 | **Last Amended**: 2026-12-12
