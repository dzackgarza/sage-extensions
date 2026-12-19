# Feature specification: Coloured-vector transporter acceptance restoration

Authority: [#277](https://github.com/dzackgarza/sage-extensions/issues/277), source revision `0a33464a50f40c2bf98571c2c3a8dce57c207a23`, issue updated 2026-12-13T18:12:47Z. The original issue retains its complete acceptance.

## Purpose

This is the successor planning representation for the exhausted `dzackgarza/sage-extensions#293:not-ready-allocation-remediation` task: #293 is closed completed with its full checklist, while the per-repository allocation refusal now names the next open work unit #277. Publishing this Authority-linked feature is the planning authority's plan revision for that successor.

Issue #277 reported that the coloured-vector transporter terminated Python with SIGSEGV while computing an orthogonal group for the public isotropic-induction path on $3U$. Its native defect was diagnosed in the issue discussion as Sage's Bliss extension compiled without `BLISS_USE_GMP` against a GMP-enabled `libbliss`; the Sage repair `a8d9669cb7` (`dependency('libbliss-cxx')`) is an ancestor of the adopted published image, the reproducer and public $3U$ calls return in that image, and the public regression `tests/lattices/test_the_coloured_vector_transporter_returns.sage` is on `main`. The issue was closed completed on 2026-11-11 and reopened on 2026-12-13 with exactly one stated reason: the issue has no acceptance or closure checklist.

This feature restores that acceptance and closure checklist in the issue body and in its durable repository copy `results/issue277-the-bliss-reproducer.md`, with the commit, test or run that decides each clause. It narrows no original clause and implements no new mathematics.

## Requirements

- FR-001: The durable record and the restored issue checklist cover every original clause of #277: the exact colour- and pairing-preserving transporter (or a proof of its absence) returning without interpreter termination; the captured graph input at the failing `canonical_form` call and the determination of whether the defect is in graph construction or the backend; the two standalone reproducers and the adopted-image verification; and the obligation that no item is ticked without its evidence.
- FR-002: Every ticked criterion names its deciding commit, public test or published-image run. The report's recorded limit — the moving `develop` image was not run on the authoring VM — remains stated and is not upgraded to a pass.
- FR-003: The restore changes only the durable acceptance record and the issue checklist; it changes no source or test and does not reopen the implemented repair.

## Acceptance scenarios

1. **Given** the original #277 body and its six comments, **When** the checklist is restored, **Then** every clause of the reported failure and required behaviour is present verbatim in scope and each completed item cites its evidence.
2. **Given** the two recorded calls in the adopted published image, **When** the durable record is compared with the issue discussion, **Then** the `canonical_form` reproducer, the $K_3$ and Petersen orders, and the public $3U$ transporter check agree with the cited runs and the recorded `develop` caveat is preserved.
3. **Given** the public regression file, **When** its location and revision are recorded, **Then** they name the actual `main` test without claiming an unrun image check.

## Key entities

- **Acceptance record**: `results/issue277-the-bliss-reproducer.md`, the durable repository copy of the checklist and its evidence.
- **Public regression**: `tests/lattices/test_the_coloured_vector_transporter_returns.sage`, already on `main`.

## Scope

Documentation only. The mathematical repair and the public test already exist on `main`; this feature restores representation and evidence for the reopened issue.
