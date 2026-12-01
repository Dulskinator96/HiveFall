# HiveFall — Recursive collaboration control protocol
Protocol: HF-RC-001 | Established 2026-12-01 | Branch: dev
State: WAITING_FOR_DESIGN_RECEIPT
Iteration: 001 (relay gate passed; design dispatch active).

## Authority and trigger
Owner directs Meta AI to REVIEW, then sends GPT the exact cue `done` in the HiveFall context. That cue authorizes GPT to initiate the next iteration; it is not a declaration that Meta's task succeeded. Do not initiate work before that cue. No background execution, automatic email sending, or independent Meta invocation is assumed. If another GPT session takes over, read this protocol and the existing game/collaboration documents first. Do not confuse unrelated uses of "done" with this workflow.

## Objective
Iterate toward a verified, publicly accessible browser prototype of HiveFall, using the existing original game as the preservation baseline. GPT integrates code and verifies; Meta contributes original visual/gameplay specifications, reviews and source proposals. Owner verifies the completed prototype. Development stays on dev; main remains reserved for verified releases and owner-authorized promotion. Free tooling preferred; no paid services, credentials in public files, or unreviewed third-party assets.

## Required iteration order (only after cue)
0. Establish revision baseline: inspect current dev files, docs/HIVEFALL.md, existing ADRs and collaboration/META.md; confirm latest iteration status and deduplicate. Do not evaluate new Meta outputs yet.
1. Update the game MD and existing ADR (create a game ADR only if none exists) with verified current project state, decisions, rationale, alternatives, risks, acceptance gates and outstanding blockers. Preserve approved work; mark proposed versus executed versus verified. Record revision and iteration ID.
2. Update collaboration/META.md with AI-to-AI handoff and explicit 5Ws: WHO (owner authority, GPT engineering, Meta task ownership); WHAT (bounded assignment and exact deliverable); WHEN (iteration, order, dependencies and handoff gate, not an invented deadline); WHERE (dev branch, exact files/URLs and base revision); WHY (owner intent and measurable acceptance). Include HOW, preservation constraints, evidence format, and next action. Provide a fresh task/issue URL if stale retrieval recurs. Make the handoff self-contained enough for another GPT session.
3. Inspect what Meta actually delivered: scoped Gmail subject/iteration search, issue/comment receipts, authorized shared files or owner-relayed response. Compare actual revision and task to dispatch; treat external claims as unverified until corroborated. Never read unrelated personal email. Do not accept a preview, screenshot, simulated victory, self-score, or suggested patch as executed proof.
4. Correlate and integrate only compatible, independently checked changes. Preserve source, approved interfaces, character identity, controls, and existing work. Run build and behavior tests where possible; record commands, outcomes, revision, failure causes and limits. If no fresh Meta receipt exists, record BLOCKED rather than recycling a stale result; proceed with independent, unblocked game work when possible.
5. Refine within the active session: diagnose failures, apply minimal changes and rerun relevant tests. Stop repeated identical failures; log the blocker and smallest next experiment. Update the game MD, ADR and collaboration ledger with accepted/rejected findings and next task. Verify commit readback.
6. Publish only a tested, rights-cleared build to the selected free static host; verify the actual served URL and revision, not simply a successful push. For the next external review, supply a fresh dispatch and return to WAITING_FOR_OWNER_CUE unless an independently verified, explicitly authorized automation exists.

## Prototype completion gate
- Approved original title/campaign/character flow preserved: 3 campaigns, 5 distinct playable selections each.
- Genuine lit 3D playable Alien Level 1 vertical slice: movement, camera, collision, contextual interaction, fog/minimap/sensors, five empty pads, root authority, resource economy, building and allied production/orders, independently operating enemy, combat and real state-evaluated win/loss. No simulated completion shortcut counted as success.
- Build reproducible from dev; runtime acceptance evidence and known limitations logged. CODE / PATTERN / PRESERVATION evaluated independently; do not claim owner visual approval before review.
- Free browser hosting with a reachable HTTPS URL, verified deployed revision, and actual gameplay smoke test. Native app conversion deferred until prototype is established.
- Completion report includes what works, tests, live URL, revision, remaining defects and decisions. State READY_FOR_OWNER_VERIFICATION only when all engineering gates pass; final approval belongs to owner.

## Initial state / handoff
Existing docs: docs/HIVEFALL.md and collaboration/META.md. Original Meta export preserved; portable preview prepared outside repo (eight binding fixes, local save adapter, syntax check only); public source import, asset publication review, dependency install/build and hosting remain pending. Gmail relay and shared calendar synchronization not yet verified. Render static hosting on dev is proposed; no live site claimed. Do not repeat setup experiments indefinitely; prioritize prototype progress.
Next action: wait for owner to prompt Meta REVIEW and then send `done`. First iteration must follow steps 1–3 in the specified order, before integrating changes.

## Iteration ledger
- HF-RC-000 | setup only | protocol established | WAITING_FOR_OWNER_CUE | game docs/ADR, Meta 5Ws dispatch, new Meta receipt review, source changes and deployment explicitly deferred.

## Owner correction — relay-first gate (2026-12-01)
This instruction supersedes independent engineering during a missing receipt for now. Establish the return channel BEFORE further game implementation or deployment. GitHub dev and fresh issues remain outbound tasks/source of truth. Meta sends actual task receipts to the owner's same authorized Gmail inbox; GPT retrieves only HiveFall-specific messages, checks the task ID and challenge, records evidence and then integrates accepted changes. Keep the address private (not in public Git). If Gmail send is unavailable, test a shared Google Drive document with scoped permissions instead. Do not open a new infrastructure experiment while the existing relay test is pending.
Gate: HF-META-004 issue #2, actual email subject HF-META-004 Relay Test and matching challenge, delivered message (not a chat preview or draft). Verify the mailbox/account and receipt independently; self-addressed email alone does not authenticate which AI authored it. Owner approval may be required. Do not send the test from GPT. Next cue: done / review relay in HiveFall context after Meta's send. Once gate passes, resume HF-RC-001 DESIGN-001 issue #3, preserving iteration order and final owner verification. No autonomous triggering is implied.
- HF-RC-001 | game MD and ADR updated; 5Ws dispatch issue #3 verified; scoped Gmail search returned zero; issues 1–3 had zero comments at inspection; no fresh Meta deliverable; owner corrected workflow to prioritize relay | WAITING_FOR_VERIFIED_RELAY | no source changes or deployment verified.

## HF-RC-001 — relay verified and mailbox hygiene (2026-12-01)
Owner cue done received; scoped Gmail search and read confirmed delivered HF-META-004 with matching challenge and issue #2 URL. Gate PASS for return transport; self-reported Meta origin not independently authenticated. Owner requests project email archiving: label HiveFall Collaboration, archive after receipt verification, search all mail for future reviews, retain message, do not delete or affect unrelated messages. No persistent Gmail filter or autonomous trigger established. Game work resumes under original gates; next receipt is DESIGN-001 issue #3, not another relay test. No design deliverable or source deployment observed in this cycle. Await owner cue after Meta REVIEW of issue #3; carry forward existing 5Ws without duplication.
