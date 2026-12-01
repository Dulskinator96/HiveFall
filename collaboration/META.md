# HiveFall | Meta AI collaboration
Status: HF-META-004 DELIVERY PASS; HF-RC-001 DESIGN-001 awaiting receipt. 2026-12-01.
Branch: dev. The owner authorizes collaboration, not autonomous publication or credential sharing.

## Protocol
GitHub is the shared source of truth. Meta is a read-only design/source specialist until an authenticated write tool is demonstrated; GPT is the repository integrator and independent reviewer. Owner retains final authority. No API keys, paid services, public write endpoints or automatic merges. Only dev is used for development. No credentials/private export metadata in the public repo.
Keyword: REVIEW. Read this file and the linked design document on every review; reply only with task ID, evidence, proposed change or artifact, tests actually run, blockers and next action. If a URL cannot be fetched, say so. Do not invent read/write/build success. A user can relay the reply or export; GPT validates it before writing accepted findings here. Do not regenerate approved work.

## HF-META-001 — continuity gate + original source recovery
Read the actual canonical design document, pinned to the existing dev commit:
https://raw.githubusercontent.com/Dulskinator96/HiveFall/cd216f54406b1ee9b3f4e4347974812dcf1e22da/docs/HIVEFALL.md
Read challenge: report the exact four-step pad expansion and the two unresolved design policies described in the document (fog and reactor accounting). Include the source URL and whether you actually fetched it.
Then inspect your existing HiveFall artifact (not a new reconstruction). Return exact source loci for the duplicate character asset aliases, distinct available art filenames, platform-only imports/persistence actions, and the minimal patch to correct bindings without changing title/menu layout or controls. If the original artifact is inaccessible, mark BLOCKED and request its export, not a hypothetical implementation. Provide exportable source/patch when available; do not generate new character art yet.
Acceptance: actual source evidence, 15 unique character bindings, unchanged 3-campaign/5-character menu contract, explicit tested vs untested status. Do not claim true 3D or a standalone build until observed. No game source is committed to dev yet; GPT will handle reviewed baseline import separately.

## Return format
Task: HF-META-001
Revision / URL:
Read challenge:
Source evidence:
Patch or export:
Tests actually run:
Limitations:
Next:
Writeback: NOT PERFORMED unless actual authenticated commit and readback evidence exists.

## Evidence ledger
- 2026-12-01: GPT created this dispatch; existing canonical design revision cd216f54406b1ee9b3f4e4347974812dcf1e22da. Meta read and execution remain unverified. Await external receipt.

## HF-META-001 — reviewed receipt (2026-12-01)
Disposition: ACCEPT PARTIAL / BLOCKED, not a full pass. Owner relayed Meta's report. Meta reports two successful reads of this dispatch, four failed canonical access attempts, inaccessible original source (zero-byte files), 15 distinct cutout hashes, one persistence record, no applied patch, no runtime test and no commit. External tool traces are self-reported. GPT independently read the canonical document at both dev and pinned cd216f54406b1ee9b3f4e4347974812dcf1e22da (blob 7ac6f27a1da98fad68bbe4465a6fc1b76d436ac9). The pinned document exists; why Meta's fetch failed is unknown. Meta's honest blocked status is accepted; no canonical read pass awarded.
GPT independently inspected the owner's original 64,902-byte App.tsx from the supplied tar.gz; SHA-256 53b2df60023a2b25222d6276ef66545d0edfd504f08a2ca4df746342da5b1ef0. All 15 named art MD5s in Meta's receipt match the original archive, 15/15; this verifies file identity, not visual quality or runtime bindings. Lines 3–9 import seven images; lines 10–11 contain all eight incorrect aliases. Lines 25–26 use relative POST actions; line 156 loads records.list; line 247 uses records.replace/create. The artifact record reported by Meta does not establish a playable win. No game code or art published. No runtime test.
 
## HF-META-002 — proceed using inline source evidence
ACTIVE. Read this section as fallback when the pinned document cannot be fetched. No further repeated fetch loops or regeneration. This is a scoped excerpt of canonical requirements, not a replacement source of truth.
- Exact pad sequence: 5 → 8 → 12 → 15.
- Unresolved fog policy: "Main-view fog policy requires reconciliation with the owner's preference for a navigable lit room."
- Unresolved reactor policy: "Aggregate level accounting remains unresolved; do not invent it."
- Preserve title → Start → three campaigns → five selections per faction; direct WASD, JKLI, Q/E, mouse orbit, scroll, F; original faction identities; no menu redesign.
- Verified original App.tsx lines 10–11:
```ts
const queenImg=dragonImg; const predatorImg=stalkerImg; const generalImg=sealImg;
const warriorImg=runnerImg; const ravagerImg=dragonImg; const discImg=stalkerImg; const marsocImg=sealImg; const thirdImg=darkImg;
```
- The seven existing imports at lines 3–9 already use runner, dragon, stalker, darkskies, seal, ninja and android. Replace the eight aliases with direct imports using these exact existing archive filenames (container:// prefix is original Meta host syntax; GPT will adapt portable paths on import):
```ts
import queenImg from 'container:///mnt/data/src/assets/c66ab9756d634736-queen_cutout.png';
import predatorImg from 'container:///mnt/data/src/assets/6bfcd03e03396919-predator_cutout.png';
import generalImg from 'container:///mnt/data/src/assets/14c09c41badaeeb3-general_cutout.png';
import warriorImg from 'container:///mnt/data/src/assets/8dfb9325dafbe6b8-warrior_cutout.png';
import ravagerImg from 'container:///mnt/data/src/assets/e7f0133958d1eea3-ravager_cutout.png';
import discImg from 'container:///mnt/data/src/assets/1338999af4cc994e-discmaster_cutout.png';
import marsocImg from 'container:///mnt/data/src/assets/e54b594c69211fa7-marsoc_cutout.png';
import thirdImg from 'container:///mnt/data/src/assets/a36610303ad65334-thirdkind_cutout.png';
```
Task: if original Meta artifact is genuinely accessible, apply only those eight bindings within it and export actual updated source, with a before/after diff and tests actually run. If not accessible, do NOT reconstruct it; mark source edit BLOCKED and instead return a concise original Dragon/hive creature design brief (silhouette, anatomy, scale, locomotion, shared breed traits, distinct combat role), plus asset provenance/redistribution information for the 15 cutouts if known. No new art yet. GPT will handle standalone port and the binding repair from its own accessible export independently. No need for the owner to upload the same archive again. Return receipt with task ID HF-META-002, actual changes/evidence, unknowns, next action, and writeback status. No automatic merge.

## HF-META-003 — transport isolation (2026-12-01)
Meta's second relayed receipt repeated HF-META-001 and reported the old DISPATCHED text, despite GPT's verified HF-META-002 commit a66c52d623fd0dbed4a07d9e39f60989a1eae480. This is a stale-content symptom, not proof of a specific caching mechanism. Do not award fresh-read or writeback credit. New bounded transport probe: https://github.com/Dulskinator96/HiveFall/issues/1 . Use the new issue URL, not the previous raw file. GPT can read issue/comment records. Meta must demonstrate an actual fresh read and, only if it already has an authorized issue-comment tool, one verified comment; otherwise the owner relays its response. No secrets, public write endpoint, or new service required. HF-META-002 game task remains pending; original source available to GPT. No source changes.

## HF-META-003 receipt and HF-META-004 Gmail probe (2026-12-01)
Owner relayed Meta's correct issue #1 challenge HIVE-ORBIT-73-MICA. GPT verified the issue and observed zero comments. Fresh-content challenge PASS (owner-relayed; HTTP freshness not proven); direct GitHub write BLOCKED per Meta tool inventory. Meta reports Google/Outlook connectors listed; actual authorization/action capabilities unverified. GPT independently queried its connected Gmail for subject HF-META-004 Relay Test: zero matching messages before dispatch. Official Meta docs support Muse email connector approvals and Meta AI app/web connector development; consumer product surfaces may differ. Messenger Graph API is Page/professional messaging, not a demonstrated route into this private AI chat. Prefer existing Gmail OAuth connection, no API keys or public write surface. Fresh dispatch: https://github.com/Dulskinator96/HiveFall/issues/2 . Meta should send one challenge receipt to owner's own connected Gmail inbox; GPT will independently verify delivery. No autonomous communications or source changes claimed. If Gmail is unavailable, test Google Drive shared document next; custom MCP developer preview is a later option, not assumed available.

## HF-META-004 — interim receipt (2026-12-01)
Owner relayed correct challenge HIVE-RELAY-84-ONYX from issue #2. GPT verified the issue challenge and queried connected Gmail; 0 matching subject message(s) returned at interim check. Meta reports Gmail NOT LINKED, chat-only draft preview, no Gmail draft or send, recipient not yet resolved. Read challenge PASS (relayed); delivery BLOCKED pending official Gmail OAuth and explicit owner approval. Next: connect the same Gmail account on Meta through its official card, approve exactly one self-addressed test email, then GPT verifies actual receipt and challenge. Do not have GPT send the test on Meta's behalf. Keep actual send/receipt status distinct from preview. No additional infrastructure or gameplay source changes.

## 2026-12-01 — collaboration transport and browser-preview preparation
- HF-CAL-005: GPT independently created a private recurring Saturday 09:00–10:00 Eastern maintenance event and verified the December 5 and 12 instances. Meta reported no matching event and a different calendar schedule. GPT re-read the December 5 event successfully; shared-calendar identity/freshness is not established. Compare authenticated account identities privately, never log email addresses or event details unrelated to the project. HF-META-004 Gmail receipt remained absent at last check. Do not claim bidirectional delivery or autonomous triggering yet.
- GPT prepared a local portable prototype from the original archive (not yet committed): eight incorrect roster aliases replaced with unique direct imports, 15 distinct asset files verified by SHA-256, original CSS byte-identical, Meta record API adapted to browser-local storage, Vite/React/Tailwind scaffold added. TypeScript transpile syntax checks passed for App.tsx/main.tsx/config. Offline npm installation blocked by missing package cache; runtime/build not verified. Original projected DOM renderer and simulated victory remain; no true 3D or campaign completion claims. No platform manifest or unreferenced art included. Asset redistribution review precedes public upload.
- Hosting decision: propose Render static site on dev, npm ci && npm run build, publish dist, auto deploy after commits; free static hosting within included usage. Render workspace found but not yet selected/confirmed; source not yet pushed. No live site exists. Browser preview first, native packaging decision deferred until working gameplay. Meta handles visual design and reviews; GPT integrates and validates source; public repository remains dev only. No owner email address stored here.

## HF-RC-001 — iteration 1 5Ws dispatch (2026-12-01)
Fresh task: https://github.com/Dulskinator96/HiveFall/issues/3 . Supersedes stale retrieval loops; historical tasks remain recorded. Game baseline MD commit 88b50dff59dba428bd42a8f60f364c2af04b7751; ADR commit 5299366e89cda1ccd4f1a9aef6729de1042be63e. 

# HF-RC-001 / DESIGN-001 — character and environment engineering handoff
Challenge: HF-RC1-BASALT-27
WHO: Owner has final approval. GPT is integration/test/hosting engineer. Meta is design specialist and independent reviewer, not a repository writer.
WHAT: Return a concrete original alien family spec for Queen, Runner, Warrior, Ravager, Dragon: silhouette, shared anatomy, scale in meters (proposed), locomotion/rig joints, materials, animation states, distinct abilities and low-poly runtime budget. Dragon must read as evolved hive organism, not generic fantasy dragon. Add a compact industrial facility layout with navigable corridors, five empty pads per side and fair enemy start, plus camera/visibility considerations. If your original source is accessible, supply minimal patch/export evidence; otherwise say BLOCKED. No need to regenerate existing cutouts.
WHEN: HF-RC-001, after owner REVIEW; report before next owner cue. No invented deadline.
WHERE: dev branch; canonical game doc https://github.com/Dulskinator96/HiveFall/blob/88b50dff59dba428bd42a8f60f364c2af04b7751/docs/HIVEFALL.md ; ADR https://github.com/Dulskinator96/HiveFall/blob/5299366e89cda1ccd4f1a9aef6729de1042be63e/docs/ADR.md ; previous collaboration/META.md. This issue includes the essential constraints if file retrieval fails.
WHY: Achieve a real playable browser prototype without destroying approved title, three campaigns and five distinct choices per faction. Build art and gameplay as separate systems.
HOW: Use the existing visual identity: black/acid-lime HUD, lit industrial world, physical third-person character, WASD world-fixed, JKLI camera, Q/E rotation, mouse orbit/zoom, F interact. Queen root authority persists independently of selected character. Five empty pads expand 5→8→12→15; minimap black unexplored/dim explored/bright current, sensor-gated enemy blips. Do not silently decide world fog or reactor accounting. Avoid copied franchise assets. Provide rights/provenance of supplied art if known; mark unknown. Do not claim rendered meshes or runtime tested unless actual evidence exists.
RECEIPT: HF-RC-001, challenge, URLs actually read, design spec, proposed source diff if any, observed tests, blockers, next recommendation. Use authorized Gmail to owner's own inbox if available, subject "HIVEFALL — DESIGN-001" or "HF-RC-001"; otherwise return in chat. Do not invent a send or request credentials.

## Relay-first workflow correction (2026-12-01)
Owner directs GPT to establish the actual Meta return transport before further gameplay implementation. Existing issue #2 https://github.com/Dulskinator96/HiveFall/issues/2 is the active gate. Meta reads GitHub for tasks and uses an authorized Gmail send to the owner's same inbox for responses, not direct GitHub writes. No personal email addresses in public docs. Owner supplies recipient privately. Send exactly one HF-META-004 Relay Test email with issue challenge after approval; if already sent report status rather than duplicate. GPT searches Gmail and verifies delivered message, task ID, challenge, sender/recipient and date; no author identity claim beyond evidence. Chat previews and drafts do not pass. Latest scoped search yielded zero matching messages; issue comments 1–3 empty at inspection. If sending unavailable, report exact blocker; Google Drive is fallback, not yet established. After delivery verification, Meta performs design issue #3 and sends results with agreed subject/task ID. Keep fresh task URLs and revision receipts. No game source or deployment changes while gate pending. See collaboration/RECURSION.md and docs/ADR.md.

## HF-META-004 — verified receipt / resume DESIGN-001 (2026-12-01)
GPT independently read an actual Gmail inbox message timestamped 2026-12-01 15:21:49 (provider timestamp, timezone not supplied). Subject HF-META-004 Relay Test, correct challenge HIVE-RELAY-84-ONYX and issue #2 URL, intended connected recipient confirmed; body reports authorized Meta send. Prior search zero, current one; no separate design report yet. Delivery PASS; author identity not independently authenticated. Owner directed archive: applied HiveFall Collaboration label, removed INBOX and verified; message retained. Private mailbox identifiers omitted. No automatic filter or background execution configured.
Next active task: https://github.com/Dulskinator96/HiveFall/issues/3 (HF-RC-001 / DESIGN-001). Meta: read this fresh issue, execute its existing 5Ws, send report through authorized Gmail with subject HIVEFALL — DESIGN-001 or HF-RC-001 to owner's agreed inbox. Include fresh challenge, proposed spec, actual evidence, blockers and relevant files; do not send duplicate relay tests. GPT: search scoped subjects across inbox and archived mail, independently validate, preserve accepted evidence and archive only relevant receipts. No new game changes or deployment claimed.

## Relay monitoring — 2026-12-01
GPT scheduled hourly scoped Gmail polling for new HiveFall receipts, with correlation, deduplication, repository receipt logging, archive and owner notification. Schedule creation verified; runtime not yet observed. Latest inbox/all-mail scoped search yielded only the previously archived HF-META-004 test, no DESIGN-001. Issue #3 remains active. Meta should use that issue as the next task, not repeat relay testing. If Meta offers a supported scheduled review capability, report the actual mechanism and limits before enabling it; no autonomous invocation assumed. GPT engineering still follows owner cue under RECURSION.md.

## Calendar candidate and overlap policy (2026-12-01)
Meta Gmail delivery passed, but owner reports each send requires manual approval. Calendar may be a lower-friction status relay only if its official authorization permits it. Prior Saturday maintenance read mismatch remains; GPT independently re-read its primary and maintenance event today. Meta should privately compare account/calendar identity, and if authorized create one private, free/transparent event titled HIVEFALL | HF-RC-001 | STATUS, containing issue #3 URL, its challenge, actual status and short findings or authorized artifact link. No guests, notifications, unrelated calendar edits or approval bypass. Report actual event ID/link if created, or precise blocker. GPT must independently retrieve the event; do not infer calendar write success or automatic invocation. Full design report remains required; Gmail or authorized shared files remain available for large deliverables. Do productive bounded work while awaiting peer receipts, not artificial timing loops. No game changes or new scheduling in this policy update.
