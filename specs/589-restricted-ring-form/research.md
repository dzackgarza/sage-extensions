# Phase 0 research: restricted-ring form allocation completion

## Preserve the original public repair

**Decision**: Reuse `e20082afd07c95f9617f4a91adf239c297bfad60` and its public regression. Original `restriction(QQ)` remains the input and returns True; the explicit regular-module form independently returns True with the same public pairing.

**Rationale**: #293 permits either a TypeError naming the expected module or True, and delivered True satisfies it. Rejecting original `V`, substituting the regular module, restoring False, requiring TypeError, or concealing numerical errors would evade/narrow the contract. Cards and #304 stay separate.

**Alternatives considered**: Reimplementation, substituted input, caller modes and concealed numerical errors are rejected. Existing public behavior and owner verification already cover the required result.

## Reuse Authority/checklist and truthful allocator conventions

**Decision**: Publish the #588-style Authority-linked feature, run the unchanged open-only allocator and mirror the already completed issue checklist into a durable result. Actual next-open/no-open/not-ready output and closed-#293 terminal evidence remain distinct. A stale #293-specific expected output uses native counterevidence rather than substitution.

**Rationale**: Baseline Authority inspection gave no #293 link, which caused the allocation refusal. The source-authority checklist and closure are now complete, so earlier PL-002 editor-provider concerns no longer describe today. #357/#288 establish genuine per-clause evidence and no repeated mutation.

**Alternatives considered**: Bare Authority bypass, a new scheduler/editor/second close, and replacing ordinary actual output with fabricated #293 readiness are rejected because they bypass planning or contradict terminal state.

## One combined execution unit

**Decision**: A single T001 binds once and reuses the completed issue checklist/readback to deliver its durable copy. Native convergence, independent audit and delivery verify the identical published SHA and existing closure. Only original mathematical/checklist clauses are ticked at landing; no post-landing workflow checkboxes or second mutation are introduced.

**Rationale**: All mathematical providers, public test and issue-body evidence already exist. The discarded two-task plans created prerequisite and exact-scope failures; one unit removes them while changing no requirement. Positional exact identity is `dzackgarza/sage-extensions#293`, with feature `specs/589-restricted-ring-form` and task `T001`, under pending `349107b2`. Non-prose allocation need not select T001 or invent a domain, and `openmath-orchestrator` is not an authenticated issue editor.

**Alternatives considered**: T001→T002 rebinding and new authentication services are rejected as cyclic or unrequested. No allocation, editor change or source/test edit is issued during planning.

No clarification remains and no performance/timeout/retry/hardening research was created.
