# CLAUDE-EXECUTION-001 — Journaled recoverable execution candidate
Date: 2026-12-10 | Project objective: SG-HF-UE5-001 | Classification: RECEIVED, SANDBOX TESTED, NOT INTEGRATED

## Provenance
Owner transferred Claude's report and two JavaScript files into this conversation. Declared origin: Claude. Cryptographic hashes confirm these received bytes only, not remote authorship.
- Original upload `Pasted markdown(1).md`: SHA-256 `0a6125cc7b875edb03afe1f0d231e3370a937dabc7b496984f7df6e105c737ed`.
- Original upload `Pasted markdown (2).md`: SHA-256 `3d1c9a37ef17fd7ef308b7fb77f0d4e8704666620a4bfe3e363b06d5e4bcdcfc`.
- Extracted `recoverable.js`: SHA-256 `836cd73e3d1aef24a4b6166919323c324d0a41a602a8e401286f5ff4eb5a0744`; 297 source lines reported.
- Extracted `recoverable.test.js`: SHA-256 `2f429e514ed49bc103f04a49bba420911b68269656f4b151beff5c881016dc07`; 232 test lines reported.
- The original source is available in the owner's handoff conversation attachments; this index does **not** claim the binaries were installed in the native UE project or committed to HiveFall.

## Independent sandbox result
GPT extracted the two uploaded code blocks as unmodified JavaScript into a temporary container directory and executed `node --test recoverable.test.js` on Node `v22.16.0`: **10 tests, 10 passed, 0 failed**. This independently reproduces a successful synthetic test run. Claude reports 10/10 in its own Node v22.23.5 Linux sandbox. **Neither execution was on owner Windows 11, port 4188, or UE5.**

The test module creates a synthetic `installer.js` and a `fakeBridge` with invented `getHandlerContract`, `registerHandler`, `listHandlers` calls. These are not verified existing UE bridge methods. Tests verify shaped failures (anchor mismatch → handler mismatch), corrections, crash reconciliation, transient pause, objective immutability, lock takeover, CRLF, and acceptance failures.

## Mechanism proposed by Claude
- Write-once `objective.json` with objective/plan hashes; resume detects changed intent.
- Append-only hash-chained `journal.ndjson` with `INTENT`, `COMMIT`, `FAIL`, `CORRECTION`, `VERIFY`, `DONE` records.
- Replay journal rather than inventing resume state; probe external effects before retrying in-doubt steps.
- Bounded corrections require current file SHA-256 evidence, scope validation and per-step attempt/correction limits.
- Tool interface restricts writes to a single-line marker insertion; no shell access.
- Bridge allowlist for read/effect operations; effect must be accompanied by a read-side probe.
- Declares DONE only after explicit acceptance checks, not installer completion alone.
- No new model, training, autonomous access, or measured UE execution.

## Independent code examination: promotion blockers
1. **Immutable plan is not immutable output.** Existing `RUN_START` compares hashes only against the supplied in-memory plan. Acceptance is limited to `file_contains`, `original_lines_preserved`, `bridge_equals`; it does not verify a real Blueprint, PIЕ movement, actor persistence or visual fidelity.
2. **Journal truncation needs custody rules.** `Journal` silently truncates a malformed tail (including a hash mismatch). Replaying a damaged/corrupted historical record as a shorter log may erase evidence of a previously committed step. Preserve the corrupt suffix in quarantine and require explicit recovery policy rather than silently losing audit evidence.
3. **Filesystem scope does not resolve junctions/symlinks.** `inScope` uses `path.resolve`, not `realpath`. Native Windows junctions could escape declared allowed roots.
4. **Windows concurrency and replacement unverified.** Fixed-name `.sg-tmp`, PID-only lock, and `renameSync` could fail with locked/editor-managed files or concurrent processes. Avoid broad production writes.
5. **Generic effect probe not enforced structurally.** `guardBridge` checks a method name exists in allowlist, but the core doesn't enforce that its declaration is read/effect or ensure every effect is matched to a safe probe. A project-specific adapter still needs to enforce that contract.
6. **Source edit primitive remains exact-string anchored.** `fsInsertAfter` matches trimmed lines and protects a one-line insertion only. It is unsuitable for the presently failing SINGULARITY JavaScript handler without a live, unique locator and a real postcondition.
7. **Transient attempt budget semantics need checking.** A transient step increments attempts before a failing call; repeated outages can exhaust the max and remain PAUSED rather than returning a precise terminal recovery state.
8. **No proof of actual Point B.** Passing fixtures shows executor mechanics under its fake world. The real installer anchor, 3D interaction, UE bridge protocol, Windows editor state and PIE tests are unknown.

These are risk findings from code inspection, not claims of exploited vulnerabilities or observed Windows failures.

## Correlation with previously received AI proposals
- **Meta**: evidence-linked PASS and correction validation complement Claude's journal; hash is integrity only, not semantic truth.
- **Grok**: structural anchors, explicit manifests, bounded idempotent checkpoints.
- **Unverified-attribution research/review**: precondition-gated/transactional edits, exact live pre-image and semantic postconditions.
- **Claude**: provides the first actual source + tests in this handoff sequence. Synthetic test success is a candidate baseline, not promotion.

## Decision / branches
- **ACCEPT** source and reproducible sandbox result as a research candidate.
- **DEFER** installing into the production SINGULARITY server or UE bridge pending code fixes, review against real files, and Windows tests.
- `HiveFall/dev`: documentation of candidate and continued recovery objective, no runtime changes.
- `HiveFall/main`: release-only; no merge.
- `HiveFall/feature/animation`: untouched.
- SINGULARITY's localhost runtime, local JSONL contribution store and editor-managed assets: untouched by this GitHub write.

## Next bounded execution hook
Read the actual current SINGULARITY installer and `public/app.js` and record fresh hashes; enumerate supported UE bridge methods; create *test copies* with matching source shape; adapt the executor only to allowlisted, unique, precondition-gated changes and real readback probes. Verify at least installer hooks, HTTP routes, hologram interaction, UE asset readback and PIE before marking SG-HF-UE5-001 achieved.

Cross-references: [HANDOFF-RECOVERY-2026-12-10.md](HANDOFF-RECOVERY-2026-12-10.md), [CODEX-HIVE.md](CODEX-HIVE.md), `../docs/FIDELITY.md`.
