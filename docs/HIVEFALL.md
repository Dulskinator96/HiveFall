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

## Owner-approved expanded game direction — 2026-12-01
Owner explicitly authorizes documentation of expanded scope; this is not the recursion engineering cue. Preserve historical evidence above; this section supersedes conflicting prospective roster/progression concepts only. Three factions: Reptilian Hives, Veyr (original eerie Grey-inspired intelligent extraterrestrials with advanced technology and hunter hybrids, replacing Predator-derived identity), Armed Forces. Original assets preserved, rights review before publication; avoid recognizable franchise designs. Preserve three campaigns and five selectable slots each; reconcile Veyr character mappings before implementation. 100 actual units per faction is the planning target; weighted costs must not silently reduce physical cap. Proposed 12 missions per faction (36 total), 12 conventional archetypes plus four supreme hybrids each (48 total). Conventional species AND all their upgrades available by level 8; levels 9–11 hybrid prerequisites and base progression; level 12 all supreme hybrids, upgrades and supreme bases available. Unlock availability distinct from purchase. Pads 5→8→12→15, proposed at levels 1/3/6/9; supreme tier 12 retains 15. Preserve four upgrades per reactor and two-max-reactor special unlock provision; reconcile prior tier-8 reactor-10 requirement and aggregate accounting before implementation.
### Proposed registry (HP; damage per hit; range metres; unlock; four ordered unique upgrades)
All figures are untested balancing seeds, not extracted AVP statistics. Late recruits must have all four upgrades researchable by level 8.
Reptilian:
- Queen 2000;60–100;5;1: egg production/fertility/regeneration/brood supremacy.
- Hatchling 35;5–9;1;1: host detection/movement/assimilation/adaptive genetics.
- Runner 100;12–18;2;1: acceleration/claws/wall traversal/frenzy.
- Drone 140;10–16;2;1: carry/harvest/regeneration/biomass bonus.
- Warrior 240;22–35;3;2: chitin/tail penetration/acid blood/berserker.
- Stinger 160;18–28;16;3: acid potency/range/attack speed/splash.
- Burrower 220;30–45;3;4: dig speed/seismic detection/ambush/tunnels.
- Ravager 480;45–70;4;5: muscle/penetration/resistance/structure damage.
- Phantom 180;35–55;3;6: camouflage/silence/critical damage/optical adaptation.
- Praetorian 700;55–85;5;7: armor/regeneration/protection radius/guardian.
- Leviathan 1100;70–110;22;8: acid capacity/range/splash/barrage.
- Dragon 1600;90–150;30;8: wings/acid glands/endurance/aerial domination.
Veyr:
- Overmind 2400;70–120;18;1: neural range/energy/command efficiency/collective intelligence.
- Probe 60;8–12;14;1: scan/flight/cloak detection/surveillance.
- Assimilator 120;10–18;12;1: extraction/abduction/conversion/reconstruction.
- Infector 150;12–20;16;2: neural range/disruption/efficiency/collective disruption.
- Stalker 240;24–36;3;3: phase distance/precision/cloak/pursuit.
- Null Caster 220;28–40;20;4: output/suppression/recharge/neutralization.
- Grav Walker 380;40–65;6;5: gravity/armor/displacement/collapse.
- Mindweaver 260;20–45;18;5: psychic range/resistance/control duration/domination.
- Phase Lurker 320;45–70;3;6: phase duration/critical damage/detection resistance/evasion.
- Aegis 900;60–95;24;7: shield strength/radius/recharge/collective barrier.
- Void Engine 1300;80–140;32;8: rift range/blast/output/rupture.
- Ascendant 1500;90–145;30;8: flight/weapons/shielding/antigravity.
Armed Forces:
- General 1800;50–90;25;1: command radius/cooldown/reinforcements/coordination.
- Rifleman 100;12–20;20;1: ammunition/armor/accuracy/coordinated assault.
- Engineer 110;8–14;6;1: repair/construction/efficiency/automation.
- Navy SEAL 220;24–38;24;2: optics/mobility/penetration/infiltration.
- MARSOC Raider 260;28–44;28;3: firepower/armor/movement/elite assault.
- Sniper 180;45–70;60;4: optics/range/penetration/targeting.
- Heavy Gunner 420;50–80;24;5: ammunition/cooling/suppression/sustained fire.
- Ninja 280;40–65;8;6: camouflage/mobility/precision/concealment.
- Android 600;55–90;28;7: processing/alloy/self-repair/adaptation.
- Assault Mech 1200;80–130;30;7: servos/weapons/shield/configuration.
- Battle Tank 1500;100–160;40;8: armor/targeting/cannon/siege.
- Gunship 1000;85–140;40;8: engines/weapons/countermeasures/air superiority.
Supreme hybrids (all level 12; HP/damage; signature): Reptilian Apex Dragon 5200/280–450 acid storm, Void Wyvern 3200/180–320 camouflage flight, Tyrannox 7000/350–550 seismic siege, Hydra Prime 5800/220–380 multi-target regeneration. Veyr Phantom Sovereign 3600/240–400 quantum cloak, Titan Overlord 6500/300–500 nanoarmor, Void Reaper 3800/260–420 phase strike, Omega Hunter 4800/280–450 predictive combat. Military ARCHANGEL 4200/250–420 transformation, COLOSSUS 7200/350–550 siege, SPECTRE-X 3000/220–400 invisibility, JUGGERNAUT 6000/280–480 defensive field. Four unique upgrades each proposed; exact effects/ranges/costs/cooldowns pending. Total 192 proposed unit upgrades. Data-driven combat includes armor, penetration, resistances, attack intervals, movement, detection, cost, abilities and counters.
Base roles HQ/resources/production/research/heavy production/defense/detection/shields. Reptilian living organic structures, Veyr seamless quantum structures, military industrial fortifications. Supreme: Living Hive Citadel/Genesis Chamber/Regenerative Barrier; Transcendent Nexus/Singularity Forge/Dimensional Shield; Strategic Fortress/Omega War Factory/Energy Dome. Proposed base tier production/resource bonuses relative to baseline: 1 0/0, 3 10/15%, 6 20/30%, 9 35/50%, 12 60/100%. Visual tiers and gameplay upgrades separate. Cheats UNLOCKALL, MAXTECH, INFINITE, ARMY100, GODMODE, REVEAL, INSTANTBUILD, EVOLVEALL, LEVEL12, NOCOOLDOWN, RESETCHEATS operate on actual state; mark assisted saves.
## Campaign, HUD, input and persistence — planning specification
Owner requires original interwoven story inspired by AVP asymmetric campaign structure; Halo Wars-style starting HQ and empty modular pads, exploration and mission success. Proposed shared world chronology across 12 missions per faction:
1 industrial outbreak (Awakening / First Contact / Containment): establish economy, scout, defeat local enemy.
2 colony tunnels (Infestation / Silent Signal / Joint Strike): rescue or capture objectives.
3 research complex (Broodmother / Neural Echo / Clean Sweep): secure laboratories.
4 underground caverns: navigate alternate routes and contested nodes.
5 jungle ruins: capture forward positions and counter ambushes.
6 power station: defend infrastructure and expand.
7 derelict city: multi-front territory contest.
8 orbital elevator: unlock full conventional roster and upgrades.
9 frozen stronghold: secure expanded bases.
10 alien megastructure: recover hybrid prerequisites.
11 planetary siege: defend research and confront rival armies.
12 convergence nexus: supreme units and base upgrades, final multi-stage objective.
Mission names and details are proposals, not copied AVP plots. Each map needs authored spawn, root, pads, objectives, paths/flight clearance, resources, cover, sensor blockers, enemy AI, checkpoints and valid win/loss predicates; symmetrical skirmish starts and narrative asymmetry distinguished. Level 1 remains 120x80m candidate; later dimensions TBD by navigation/performance. No simulated victory.
HUD: preserve acid-lime/black and top-right minimap; main lit 3D view, top resource/population/tech counters, left objective tracker, bottom selection portrait/HP/abilities/orders, contextual construction radial on pads, alerts and pause/save menus. Tactical overhead view plus existing third-person direct control, both same underlying simulation; fog minimap black/dim/bright and sensor-gated enemies, main-view policy unresolved.
Input action abstraction: preserve world-fixed WASD, JKLI camera translation, Q/E rotation, mouse orbit/zoom, F interact, Shift+T Queen transformation in direct mode. Proposed tactical mode Tab toggle, left click selection/drag, right click contextual order, Shift add/queue, A attack-move (tactical only), Ctrl+1–9 assign group and 1–9 recall, Space latest alert, Home root, B build, Esc cancel/pause. Controller contextual presets use left stick cursor/direct motion, right stick camera, south face select/confirm, east cancel, west root focus, north alert, LB modifier, RB ability, LT group modifier, RT command wheel, D-pad groups, menu pause, view mode toggle; contextual order via wheel or remappable input. Provide Xbox, PlayStation, Switch Pro/Joy-Con and Steam-compatible profiles with correct physical glyphs, native/emulated mappings, deadzones, sensitivity, invert axes, reconnect handling and device testing; no guaranteed browser support for every device. Custom layout editor starts empty, permits unassigned actions, detects conflicts per context, captures buttons/axes/chords, saves named profiles, validates essential actions before activation, provides keyboard fallback/reset and import/export. Preserve existing default controls; no claim of popularity ranking without evidence.
Persistence: versioned IndexedDB local saves, manual slots, rotating autosaves at milestones, checkpoint and full match resume, separate settings/control profiles, atomic transactions, checksums/validation, last-known-good fallback, migration tests, export/import backup, no overwrite without explicit confirmation. Store mission/unlocks/research/resources/units/buildings/orders/objectives/fog/RNG/AI/time/cheat flags and schema version; restore deterministically. Browser storage eviction/private mode/device changes can cause loss; request persistent storage where supported and offer user-owned export, never promise zero loss or cloud sync. Acceptance: reload/restart, interrupted save, corrupt slot, old schema, offline, device remap/reconnect, cheat separation and 100 units per faction stress. Research reference: AVP Extinction PS2 manual https://gamingalexandria.com/ps2/Aliens%20Versus%20Predator%20Extinction/Aliens%20Versus%20Predator%20Extinction%20-%20Manual.pdf (grouping, selection, contextual orders, root/alert jumps); MDN https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API (browser mapping and connection handling). Halo Wars detailed manual and AVP damage correlation still pending. No source changes, asset publication, deployment or new Meta task authorized; active HF-RC-002 remains gated by owner cue.

### Reference correlation and input refinement
Halo Wars original manual confirms contextual circle menus, construction sites, resource pads, unit/structure research and tech prerequisites: https://www.gamesdatabase.org/Media/SYSTEM/Microsoft_Xbox_360/Manual/formated/Halo_Wars_-_2009_-_Microsoft.pdf ; controller reference https://www.halopedia.org/images/4/4d/HW_Manual.pdf . Proposed modern controller preset supersedes earlier tentative mapping: physical south select/confirm (Xbox A/PS Cross/Nintendo B), east cancel (B/Circle/A), west contextual order (X/Square/Y), north special (Y/Triangle/X), LB global army, RB local army, LT group modifier, RT selection cycle, D-pad groups/navigation, menu pause, R3 view toggle. Provide separate Extinction-inspired preset for original group/root/alert actions; exact chords to be accessibility-tested. Double click selects same type; tactical keyboard A attack-move only, no conflict with direct WASD. Custom blank gameplay mappings cannot disable recovery navigation. HUD keeps top resources/tech/population, objective tracker left, minimap top right, bottom health/selection/orders, contextual radial construction/building actions; locked entries expose requirements. Narrative working title Convergence War: human excavation releases dormant reptilian life and activates Veyr network; hives seek survival/evolution, Veyr recover ancient technology, humans contain and defend; original interwoven plot, not copied franchise story. Shared simulation across views. Browser save persistence reference https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria ; storage persistence not guaranteed against user deletion or device loss. Portable backups required. All defaults proposed pending owner review and hardware tests.

## Owner correction — asymmetric campaigns and reproductive lifecycle (2026-12-01)
Distinct faction stories and independently authored maps supersede shared map chronology. Reptilians initially face basic Armed Forces only; no Veyr in introductory levels. Proposed first Veyr encounter level 7. Difficulty increases gradually via roster, tactics, numbers and objectives. Optional faction tutorial before level 1, skip and replay; no forced progression or unearned upgrades. Proposed mission sequences (1–12): Reptilian Awakening, First Brood, Infestation, Underground Dominion, Breakout, Broodmother, Unknown Presence, Genetic Dominion, Territorial Ascension, Ancient Blood, Genesis, HiveFall. Veyr Arrival, Silent Observation, The Acquisition, Neural Echo, Broken Signal, Quantum Threshold, The Living Anomaly, Ascendant Intelligence, The Forgotten Network, Singularity, Beyond Matter, Transcendence. Armed Forces Emergency Response, Missing Personnel, Containment, Blackout, Broken Perimeter, Counteroffensive, Unknown Contact, Operation Vanguard, Iron Fortress, Project Omega, Last Battalion, Final Exodus. These are proposed original narratives, not copied AVP plots. Preserve existing base/root and five empty pads.
Owner-required reproductive lifecycle: Queen produces egg sack holding up to 30 eggs; spider-like hatchlings burrow into host, incubate, exit host, dig into ground and form underground cocoon; emergent organism leaves hive node, slime/webbing and visible burrow. Queen can only emerge from special royal egg. Egg and egg sack have separate upgrades. Proposed level 1–8 egg upgrades basic incubation, shell, hatch speed, host detection, compatibility, incubation efficiency, resistance, maximum adaptation; sack upgrades standard production, membrane, rate, biomass efficiency, regeneration, parallel maturation, defensive secretion, maximum efficiency. Capacity stays 30 per sack. Proposed host mapping small wildlife→Runner, security→Drone, infantry→Warrior, heavy infantry→Ravager, recon→Phantom, large native creature→Praetorian, massive aquatic/native creature→Leviathan, large aerial creature→Dragon; special egg→Queen. Host mapping provisional, cannot bypass campaign/research gates. Hive nodes separate from construction pads; proposed local sensing/regeneration, bounded instanced slime/webbing visuals. Atomic population reservations, valid terrain/hosts, death/cancel cleanup, saved lifecycle timers and deterministic restore required. Royal egg requirements, multiple Queens and root succession unresolved; existing root-loss defeat preserved. Costs, timings and exact host mapping pending. Documentation only; no engineering cue, code changes or deployment.
