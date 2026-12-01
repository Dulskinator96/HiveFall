# HiveFall — Development source of truth
Date: 2026-12-01. Branch: dev. Main reserved for verified releases; no promotion without owner review.

## Owner intent
Original direct-control third-person tactical RTS inspired by AVP Extinction's tactical atmosphere, asymmetrical factions and reconnaissance, and Halo Wars' modular base building. Preserve approved title, acid-lime/black UI and selection flow. Reference games inform mechanics, not copied assets.

- Title → Start → exactly three campaign choices → five playable characters for selected faction → Level 1.
- Aliens: Queen, Runner, Warrior, Ravager, Dragon; missions Awakening, Infestation, Broodmother.
- Predators: Predator, Stalker Sniper, Disc Master, Third Kind, Dark Skies; missions First Hunt, Honor Trial, Apex.
- Armed Forces: General, Navy SEAL, MARSOC Raider, Ninja, Android; missions Containment, Joint Strike, Clean Sweep.
- Preserve breed/faction integrity. Full production roster of 12 types per faction and special evolutionary branches is later scope; selection roster is 15.
- Direct character control: WASD (world-fixed), JKLI camera translation, Q/E rotation, mouse drag orbit, scroll zoom, F contextual interaction. Root authority remains Queen/Mothership/General even with non-root playable selections.
- Equivalent enemy start: root, resources, five empty pads and fog; independent economy, construction, upgrades and combat.
- Large illuminated industrial 3D facility, proper collision, depth and character scale. Tactical minimap top-right; unexplored black, explored dim, current area bright; sensor-dependent red enemy blips. Main-view fog policy requires reconciliation with the owner's preference for a navigable lit room.
- Expand pads 5 → 8 → 12 → 15; barracks, reactors, factories, shields. Faction economies: hunting/hive, abduction, mining. Hard enemy +250; leader +400. Queen eggs/hatchlings and Shift+T transformation; predator teleport/abduction; General air strike/tactics.
- Four upgrades per reactor, ordinary unlocks through level 6, tier 8 requires reactor level 10; two fully upgraded reactors unlock special species and production/resource boosts. Aggregate level accounting remains unresolved; do not invent it.
- Win by destroying enemy root and base while preserving own. Campaign completion unlocks maps.

## Preservation and audit
Source: Hivefall+Design+Bible (1).tar.gz. Original remains unmodified; not published.
- Export includes App.tsx, index.css, image assets and .clippy/vfs-manifest.json. Exclude Meta export metadata, private identifiers, credentials and unreviewed reference images from the public repo. Review asset provenance and distribution rights.
- Prior source audit found seven imported roster images used across 15 characters; eight aliases are incorrect despite distinct cutouts existing. Correct asset bindings before generating new images.
- Current viewport is projected HTML/CSS and PNG artwork, not a genuine 3D scene. Character portraits are not animated runtime meshes.
- Export uses Meta-specific asset references and persistence actions; portable host/build and save adapter required. No standalone runtime or performance tests yet.
- Dragon redesign should share hive ancestry rather than conventional fantasy-dragon silhouette. Keep approved interface, character registry, controller, camera, rendering, combat, economy, construction, faction rules, AI, fog, missions and saves separate.

## Progression to first playable milestone
1. Review and import source and authorized assets into dev, preserving baseline.
2. Establish reproducible local browser build and preserve menu visuals.
3. Fix character mappings; verify exactly three campaigns and five unique selections per faction.
4. Evaluate Three.js browser-first rendering; engine choice not final. Implement lit physical room, collision and perspective camera with honest placeholder mesh until rigged assets are ready.
5. Implement playable Alien Level 1: Queen, exploration, biomass, reactor construction, allied production and orders, independent enemy economy/combat, fog/sensors and state-evaluated victory.
6. Expand remaining factions and missions after vertical slice verification.

## Acceptance gates
CODE: actual build and behavioral tests, evidence and limitations.
PATTERN: owner-reviewed silhouettes, coherent faction identity, usable scale, industrial lighting.
PRESERVATION: approved menus, controls, gameplay rules and source retained; no unrequested redesign or merge to main.
Use free tools and local execution. Distinguish proposed, implemented, executed and verified; do not claim results from unrun code. Maintain this document as an AI-to-AI handoff.

## HF-RC-001 — iteration 1 intake (2026-12-01)
Owner cue `done` received. Baseline: protocol commit 2a5c8c97a420925d72c86e249de20a34dfa180b3; canonical design blob 7ac6f27a1da98fad68bbe4465a6fc1b76d436ac9. Checked dev: package.json absent; docs/ADR.md absent. Portable source prepared outside repo; eight roster fixes, original CSS preserved, local storage adapter; syntax only, no reproducible build/runtime yet. Prior collaboration evidence: issue read success; Gmail and calendar relay not established. No new Meta output assessed at this stage. Next: formalize decisions, dispatch 5Ws, then inspect scoped receipts and independently advance unblocked engineering. Preserve title/menu flow; no asset publication until rights reviewed; no simulated win or 2.5D mislabeled as 3D.

## HF-RC-001 — relay-first pause (2026-12-01)
Game MD/ADR and 5Ws completed; design dispatch issue #3 remains queued. Owner corrected priority: prove Meta's return channel first via existing HF-META-004 Gmail test (issue #2); zero matching messages at latest scoped check, no direct issue comments at review. No fresh design deliverable or gameplay implementation accepted in this iteration. No server deployment. Resume engineering after independent delivery verification. Canonical game requirements remain unchanged.

## HF-RC-001 — return-channel gate passed (2026-12-01)
GPT independently retrieved an actual inbox message for HF-META-004, matching the challenge and issue #2 URL, with intended mailbox confirmed. Delivery verified; Meta authorship is reported in the message rather than independently authenticated. Owner requests collaboration mail archived; verified receipt labeled and archived, not deleted. Engineering pause for relay lifted. Next: retrieve Meta's DESIGN-001 deliverable for issue #3, compare source/revision, integrate only verified compatible findings. No new design receipt, source build or live deployment observed in this check; original project remains preserved.

## HF-RC-001 — design receipt and first tested rule component (2026-12-01)
Meta DESIGN-001 actually received in Gmail with correct issue #3 task and challenge; already labeled/archived. Meta reports issue read and canonical fetch failures, no usable App.tsx/assets.ts, no meshes/runtime and unknown redistribution rights. Accept proposed coherent shared chitin/crest/membrane anatomy, folded-wing acid Dragon (not final visual approval), mirrored facility concept and performance budgets as design candidates only. Scale proposals Queen 3.2m tall, Runner 1.1m, Warrior 2.1m, Ravager 2.6m, Dragon 3.5m shoulder/7.5m wing span. Facility 120x80m, 8m spine, 6m corridors, 6x6m pads; validate geometry before use. Five model budget sums 36,500 triangles; not a measured scene budget. Listed shared rig groups total 27, not claimed 28; Queen re-queening conflicts with root survival rule and is deferred; 60fps on RTX4070 laptop is unmeasured and not target-owner-hardware proof. Fog and reactor accounting unresolved. Preserve UI/controls. Source inspection of portable App.tsx: startLevel occupies pad 0 with HQ despite five-empty requirement; enemy tick chooses random labels rather than validated state transitions; completeLevel invoked by SIMULATE WIN button. No accepted runtime victory.
Implemented isolated asset-free rule candidate src/matchRules.mjs and tests/matchRules.test.mjs, commits 019897fc142488041ac6058a046f7467704c0172 and 26128c1c788f68b81675059f2e03828267656440. Actual Node v22.16.0 command node --test tests/matchRules.test.mjs: 11 passed, 0 failed; local Git blob hashes match readback exactly (source 3518c0c40926f8e456ebcb87ed6582ed6308c966; tests 61d1fa711185c3753f4ac483284d9d247345b8fc). Rules initialize equal independent five empty pads, exact expansion sequence, require enemy root and base destruction with own both surviving. Conservative own-root/base loss and simultaneous loss => defeat is provisional. Not wired into React; no browser build, full AI or live deployment. No art published; source rights pending. Next task issue #4: review rule semantics and refine layout/rig before integration.
