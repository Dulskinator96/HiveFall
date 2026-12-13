# FIDELITY PACKET — HiveFall
**Packet ID:** FID-HIVEFALL | **Scope:** HiveFall only | **Captured:** 2026-12-02 | **State:** PAUSED_FOR_OWNER_RESUME
**Invocation:** Boot HiveFall / GPT FIDELITY hivefall. Read this packet, then the current authoritative sources before acting. This is an AI-to-AI acceptance contract and recovery route, not a second game design, release approval, or proof of runtime completion.

## 1. Identity and non-negotiable intent
HiveFall is an original science-fantasy, asymmetric RTS/direct-control game. The player must feel that the creatures, environments and physical phenomena could exist. The user values elegance, smoothness, radiance, atmospheric depth, realistic anatomy and convincing material/lighting interaction. Artistic fidelity is a product requirement, not final polish. AVP Extinction and Halo Wars supply interaction/strategy inspiration, not copied IP or assets. TowerFlow's camera technique may be reused as a method only; no collaboration-room design, code or unrelated project goals imported by default. One HiveFall product, one shared simulation, one internal Game Transformer. Keep dev and feature/animation roles separate; main reserved for verified owner-approved releases. Free/local-first; no paid service or engine migration assumed.

## 2. Canonical experience to preserve
- Three factions: Reptilian Hives (biological infestation/evolution, Queen), Veyr (extraterrestrial abduction/reconstruction, Mothership), Armed Forces (industrial/logistics/combined arms, General). Root authority independent of playable selection. Faction mechanics, models and sound identities must not collapse into reskins.
- Twelve campaign missions per faction (36 planned), five initial playable selections per faction, 100 actual units per faction; 36 conventional and 12 supreme archetypes planned; conventional progression through level 8, four supreme archetypes per faction at level 12. Follow current canonical roster and tech gating, not illustrative labels or arbitrary starter fixtures.
- Five initial empty construction pads, separate HQ/root, expansion 5→8→12→15; preserve faction-dependent production/defense/research, resource scarcity over time, exploration beyond objectives, fast-completion awards and deadline qualification. No invented timers or economy balance.
- Queen egg sack up to 30 eggs, independent sack/egg upgrades, hatchling/host attachment/incubation/exit/burrow/cocoon/emergence plus persistent hive node/webbing; royal egg only for Queen. No free arbitrary conversion or duplicate resources/population. Root succession and exact balance still unresolved.
- Full RTS and third-person are first-class modes, one authoritative simulation; entry choice, selected owned-unit possession, camera centers unit, optional first-person view, immobilized egg can be controlled for lifecycle actions. Both perspectives must support the required experience; no forced switching to compensate for missing core functionality. Tutorials per faction and mode, saves, remappable keyboard/controller controls, skirmish modes and campaigns remain canonical future scope.
- RTS camera translation remains screen-aligned at every orbit angle; direct character WASD world-fixed; independent camera poses, Shift/controller speed boost. Small hollow circular pointer (12 CSS px current candidate), tap nearest friendly, hold expands radius, release selects living owned units only. Orders and input ownership never depend on enemy selection. Minimap direct pan/drag, orders, hollow red mission triangle/boundary, yellow interest outline, unit/base indicators, black unexplored/dim known/bright current vision, detected hostile locations gated; actual unit enters zone to reveal objectives, not camera. No permanent right-side control clutter; contextual bottom actions and top-right tactical map. Preserve current bindings where approved; resolve conflicts explicitly.

## 3. Visual and audiovisual fidelity contract
| Dimension | Required target | Current evidence / gap |
|---|---|---|
| Species anatomy | Distinct plausible skeletal proportions, mass, articulation, muscles/membranes; shared ancestry not same mesh scaled | Procedural primitives/same-family placeholders; production mesh/rig absent |
| Reptilian Queen | Crown, reinforced load-bearing/reproductive anatomy, egg deployment and transformation | Functional root fixture, not accepted model |
| Runner / Warrior / Ravager / Dragon | Agile low-profile gait; armored articulated predator with crest/spines/tail; heavy mass and reinforced anatomy; integrated wings and folded clearance respectively | No production silhouettes, skin weights, species clips or flight verified |
| Egg / hatchling / cocoon | Organic shell and membrane, arachnid-like limbs, host stages, subterranean emergence and persistent residue | Candidate state transitions and placeholder shapes only |
| Veyr / military | Obsidian ultraviolet phase technology vs recognizable angular manufactured steel/blue instrumentation; distinct locomotion and effects | Complete content and systems absent |
| Infrastructure | Ribbed organic brood/reactor/evolution/barrier/node; luminous internal biomass and grounded pads; faction-specific architecture | Primitive structures and one build action |
| Environment | Detailed industrial research installation, believable scale, wet weathered steel/concrete, local warm lights, shadows, depth, organic infestation | Basic room and floors; current graphical fidelity FAIL |
| Materials / lighting | PBR chitin plates, flexible membranes, roughness/normal maps, controlled emission and local illumination; reflections/contact shadows | Simplified shading; no approved production materials |
| Weather | World-space rain only exposed areas or authored leaks; wetness by material/exposure, accumulation/drainage, puddles/ripples, splashes/runoff; spatial sound | Not implemented as production system |
| Animation | Distinct locomotion/turn/idle/breathing, contact, weight transfer, windup/strike/recovery; reproduction, construction, ascension, death; consistent at both camera distances | Simplified motion; original 8-frame GIF is reference, not a rig |
| Sound / VFX | Semantic event-correlated surface/creature/impact audio, UI, spatial ambience, adaptive music, controlled particles and light; no presentation-driven damage/rewards | Production audio/VFX library and bindings absent |
| HUD | Clean integrated resource/selection/command panels, legible tactical indicators, contextual affordances | Updated 07 candidate not owner tested |
| Performance | Responsive smooth frame delivery, appropriate LOD/instancing/quality tiers; candidate 60fps/1080p, measured actual 100-unit stress on target host | Unmeasured at production scale |

### Original reference register
See [visual-contracts.json](../transformer/visual-contracts.json) for exact SHA256, dimensions, original names, planned repository paths and production requirements. The references below are actual recovered originals, not new replacements. Their binary repository import is still pending.
- `art.rts.awakening`: Reptilian Hivefall: Awakening RTS Command.png → `docs/concept-art/awakening-rts.png`; SHA256 `a0f0b1949838ff51b5162893f781e8e424a4dd5cac3a8951dc770076ee967dad`.
- `art.factions`: HiveFall Faction Design Reference.png → `docs/concept-art/faction-reference.png`; SHA256 `00770ab10b19b1e376f775b6da9fc1cb5200d3e8351781754b35c02791e4a0a0`.
- `art.structures`: HIVEFALL Faction Structures Infographic.png → `docs/concept-art/faction-structures.png`; SHA256 `f21ef89a25c11fb1b5c7e19eb2e4ce5246b3a8971981966794468873c2e4a54e`.
- `art.warrior.motion`: Alien Evolution in the Industrial Arena.gif → `docs/concept-art/warrior-motion.gif`; 8 frames at 300 ms/frame; SHA256 `fda60a6dc437257db6f7dd2738133675d584ab3f5de4a8c7b73ba62e3e23d01a`.
- `art.supremes`: HiveFall: Hybrid Faction Lineup.png → `docs/concept-art/hybrid-lineup.png`; SHA256 `09cd5152557e5444ba1e25ed8d64a17018668c33fd387e8ced6a4122d00cbfcb`.
Reference artwork governs aesthetics, not conflicting illustrative stats or text. Do not bake a concept screenshot into the game, reproduce a copyrighted franchise asset, or call a static image an animated skinned runtime model. Reopen actual images/motion before judging visual fidelity. If missing, mark REFERENCE UNAVAILABLE and stop visual acceptance, not all independent engineering.

## 4. Baseline vs expectations — evidence classes
- OWNER_OBSERVED: greybox-06 rendered on desktop; previous desktop WebGL2 observation established renderer availability, not artistic fidelity. Owner rejected primitive room, noninteractive eggs, right-side clutter and missing established functionality. Pattern gate FAIL.
- REPO_DIRECT: greybox-07-lifecycle candidate at `bb39a99c3dcdcb73532f36cef2b777f0b3b7d742`, HTML blob `289933c70c457778ecf926e861b6342c5aa5b9fa`. Entry modes, selected-unit possession, optional first person, contextual controls and resource-gated egg-to-Drone lifecycle included; no fresh browser or owner acceptance. Prior 19 isolated JS and 16 mocked DOM/Canvas integration checks recorded in ADR-012, not a visual or real navigation pass. Costs, seed roster, sack inventory guard and timings are provisional test fixtures.
- REPO_DIRECT: transformer has 33 dependency nodes and 11 animation ADR references, planning and no-op behavior recorded. Not a complete asset manufacturing tool; no real production speedup demonstrated.
- OPEN: all original binaries not yet imported; no accepted meshes/rigs/textures/clips/sound, native renderer benchmark, full gameplay/campaign, production-scale frame evidence, shared live Collab Room or deployment. No engine migration or hiring authorized. The previous Meta prototype remains historical, not the approved deliverable.

## 5. Production strategy and verification
1. Recover/import exact reference files with checksums and rights review. Work with species-specific anatomy, high-detail sculpt, retopology, UVs, physically based maps, skinned rigs, IK and clip contracts. Use original/rights-cleared content. Review actual technical-art references in visual-contracts.json (wet materials, creature animation, material/rendering). Specialists are reference sources, not hired collaborators.
2. Use one complete production experiment: anatomically convincing Warrior + genetic reactor + realistic wet industrial environment, with actual 3D mesh, rig, motion, collision, localized light, materials, rain, spatial sound and synchronized VFX. Reuse the same assets in a measured browser/native rendering comparison only if needed; keep current runtime intact. No migration based on promises.
3. Transformer threads entity/event IDs through geometry, rig, materials, animation, audio, VFX, collision, gameplay and build. Simulation owns outcomes, not animation. Use deterministic assembly and source/output fingerprints; modify only affected dependencies; distinguish spec, proposed recipe, generated asset, imported asset, executed build, verified artifact.
4. CODE: independently test gameplay, state/ownership, lifecycle, both cameras, input at multiple headings, build/runtime, output hashes, event idempotence; repeat earlier passing cases. PATTERN: inspect actual front/side/back silhouette, joint/gait behavior, dry/wet/sheltered scenes, synchronized clips/sound/VFX, same-camera comparison to originals, owner visual approval. PRESERVATION: no unrelated changes to canon, identities, controls, reference bytes, approved visual designs, original gameplay or project boundaries. Measure actual frame times, memory and quality on target hardware; use separate gates, not averaged scores. For experimental production promotion, target ≥80% measured representative first-attempt reliability against a baseline and zero critical preservation failures; not a claimed result.
5. Next: after explicit resume, establish asset production capability and demonstrate the complete experiment; actual owner playtest follows. Keep issue reports private unless explicitly shared; do not infer live screen access. Meta optional bounded production specialist only, no broad redesign, no historical dispatch reactivation without authorization.

## 6. Recovery anchors (observed blobs on 2026-12-02)
| Repository-relative file | Branch | Blob at capture |
|---|---|---|
| `docs/HIVEFALL.md` | `dev` | `092bffe64f6b3aebfe3a239caf68a48956e6badc` |
| `docs/PRODUCT-OUTLINE.md` | `dev` | `da07cc8f23e1d48d9b746ad1b0568291585c256d` |
| `docs/ADR.md` | `dev` | `ec5feadb03518b16db860bb52a725e0ae28296f8` |
| `transformer/visual-contracts.json` | `dev` | `f45d87b3696ea8d7764c911b02f8fd32dbd23ff6` |
| `transformer/manifest.json` | `dev` | `6d48d77247021d5b3659214e3d5e40002267c620` |
| `docs/content-creation/ADR-ANIMATION.md` | `feature/animation` | `554153a929db2a930db1ca209e2a1beddf1c8142` |
| `preview/hivefall-3d.html` | `dev` | `289933c70c457778ecf926e861b6342c5aa5b9fa` |
| `collaboration/RECURSION.md` | `dev` | `12921a2b44409723fb42d76255c94300c89c604d` |
Read latest refs and inspect exact changes before consequential actions; these are fingerprints, not immutable branch heads. [Game](HIVEFALL.md), [product outline](PRODUCT-OUTLINE.md), [ADR](ADR.md), [visual contracts](../transformer/visual-contracts.json), [animation ADRs](https://github.com/Dulskinator96/HiveFall/blob/feature/animation/docs/content-creation/ADR-ANIMATION.md), [resume protocol](../collaboration/RECURSION.md). No new permissions or engineering activation from this packet. If a source conflicts with the packet, preserve the conflict, consult newer explicit owner decisions and mark unresolved; do not silently downgrade. Capture changes in the relevant existing sources and this packet's dated evidence as needed; no separate competing design or repeated full transcript.


## 2026-12-03 — Owner-authorized alternative: Unreal AI workflow and phone-first tower defense exploration
Owner requests the AI-assisted Unreal method be logged as an alternative, and wants a playable mobile game to explore. Reference: Unreal Sensei candidate tutorial https://www.youtube.com/watch?v=R_HFCPd5eAw (chapter outline: MCP 06:07, C++ 21:17, properties 44:11, Blueprints 1:01:08, artwork 1:19:11, game logic 1:38:18, level design 2:03:21, UI 2:09:49). Exact video identity and full transcript remain unconfirmed. Official experimental editor tooling: https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor . Evaluate installed compatible UE version, authorized local tools, actual editor edits/rendered output and cost before any migration; never expose an unauthenticated editor endpoint. Phone is the portable play/creative direction surface; desktop is richer production. Separate tower-defense play experiment may explore levels, enemies, defensive placement, upgrades, progression and fun through a lightweight touch-first browser prototype. These exploratory mechanics do NOT replace or revise HiveFall's original RTS/third-person factions, campaigns, controls, visual fidelity or pause on full production. No migration, native iOS build, engine installation or paid dependency authorized or demonstrated. Public-safe summary only; no private handoff content, credentials, personal details or proprietary assets transferred.


## 2026-12-11 — Mathematical fidelity projection v1
Documentation-only; pause and original canon remain intact. F=(K,R,H,D,S,E), where K=sections 1–3, R=relationships below, H=protected requirements in sections 1–3 and 5, D=production dependencies in section 5, S=dated evidence in section 4 and subsequent checkpoints, E=section 6 and reference register. Pre-projection blob 43d83f70dcf1dba63d4b7173723427ccf6d77f7b. No private continuity material imported.

| Relationship | Mathematical binding / acceptance |
|---|---|
| Factions | F={Reptilian Hives,Veyr,Armed Forces}; distinct production, root authority, audiovisual identity |
| Campaign | 3×12=36 planned missions; five initial playable selections per faction; actual unit count per faction ≤100 |
| Progression | conventional through level 8; level 12 unlocks four supreme archetypes per faction; canonical roster controls |
| Construction | initial empty pads=5, expansion sequence 5→8→12→15; HQ/root separate |
| Lifecycle | Queen→egg→hatchling→host attachment→incubation→exit→burrow→cocoon→emergence; persistent node/webbing; sack capacity ≤30 eggs; royal egg required for Queen |
| Simulation | RTS and direct modes read/write one authoritative state; possession requires owned living unit, subject to explicit egg lifecycle control |
| Camera | direct velocity=s·worldInput, independent of camera yaw; RTS pan=s·Rz(yaw)·screenInput; independent poses |
| Selection | eligible={living owned units within selection rule}; hostile selection cannot grant order authority |
| Fog/objectives | reveal requires actual unit entering zone, not camera; visibility gates hostile indicators |
| Art | source region→anatomy/geometry→rig/material→motion→matched camera render→perceptual acceptance |
| Weather | exposed world-space surfaces or authored leaks→wetness/accumulation/drainage→ripples/splashes/runoff and spatial sound |
| Transformer | entity/event ID→geometry/rig/material/animation/audio/VFX/collision/gameplay/build; simulation owns damage and rewards |
| Production | reference recovery→Warrior+reactor+wet industrial scene→actual runtime and matched-view comparison→independent CODE/PATTERN/PRESERVATION |
 
For each requirement r, R_r(S)∈{1,0,?}; failed set contains only established false predicates. Candidate correction maximizes expected owner-aligned gain minus justified cost/uncertainty, subject to authorized feasibility and protected non-regression. Observer attainment O_i=(actual_i-baseline_i)/(ideal_i-baseline_i), using frozen comparable measurements; equal targets use preservation, unknown stays unknown. This projection is not a full executable encoding: read all canonical sources, exact roster, assets and current runtime evidence before reconstruction or acceptance. No fresh build, test or project resume.

## Precision V2 — candidate executable relationships
All parameters not canonically specified remain unknown. Each row defines state/input, transition, invariant/boundary and oracle; bind exact code and units before execution. Documentation only, no resume.
| Domain | State and transformation | Protected boundary and verification |
|---|---|---|
| Direct control | u=(signed W/S,signed D/A); v=s u/max(1,‖u‖); p'=p+v dt before collision | yaw-independent; zero input zero velocity target; compare headings and collision |
| RTS camera | pan=s Rz(yaw)u_screen dt; independent stored pose | screen-aligned at every orbit; test cardinal and intermediate angles |
| Ownership | eligible={u:alive(u)∧owner(u)=player}; selection=eligible∩pointer region | enemy never grants orders; test hostile, dead, empty and hold selection |
| Population | N_f'=N_f+spawn−death; spawn only if resulting N_f≤100 | actual units, not UI count; test cap and concurrent spawn |
| Construction | pads=(5,8,12,15) by canonical expansion; build requires eligible empty pad and resources | root separate; no negative resources or double occupancy |
| Lifecycle | finite state machine of canonical Queen→egg→hatchling→host→incubation→exit→burrow→cocoon→emergence; sack≤30 eggs | legal transitions only; royal egg succession; timing/cost unknown unless sourced |
| Progression | faction×mission index, 3×12; supreme unlock at 12, four archetypes per faction | canonical roster; no premature unlock |
| Combat | HP'=max(0,HP−D(attacker,target,state)); D unresolved until canon bound | simulation owns damage/reward, event idempotence; no invented armor formula |
| Fog | visible(x)=actual eligible unit sensing x; explored'=explored∪visible | camera alone cannot reveal objective; test hostile indicator gating |
| Geometry/rig | p_world=M p_local; skin p'=Σ w_j M_j p, Σw_j=1 | distinct anatomy, valid weights and contact; compare original silhouettes and motion |
| Projection | q=PVMp; divide by q_w when valid; matched camera | reference landmarks in pixels, clipping and composition; no proxy acceptance |
| Light/material | L_o=L_e+∫f_r L_i max(0,n·ω)dω; declared color/exposure | chitin, membranes, wet steel and concrete; matched linear-light render plus owner verdict |
| Rain | m'=m+dt(inflow−outflow), bounded nonnegative; exposed or authored leak only | dry sheltered regions, drainage and correlated impact events |
| Audio/VFX | shared event ID/time/location; y_c=Σ h_ci*x_i for stationary paths | spatial response and event timing; presentation cannot cause damage |
| Networking | authoritative ordered state transitions; duplicate event IDs idempotent | future scope; test convergence under loss/latency when implemented |
| Performance | frame time=1000/fps ms; candidate 60fps implies 16.67ms average at 1080p | actual 100-unit stress, report distribution and memory; candidate not approved threshold |
| Transformer | dependency graph entity/event→assets→build; affected closure only | source/output hashes and actual imported/runtime artifacts; no generated-spec proxy |
Subjective setup: owner evaluates matched views and actual play on anatomy, composition, material realism, motion, sound, atmosphere, UI and intended experience. Record each as accepted/rejected/unknown with rationale, reference and revision; never average away rejection or substitute pixel error. Freeze reference and objective metrics before trial. CODE, PATTERN, PRESERVATION separate; OBE attainment=(actual−baseline)/(ideal−baseline) only for comparable numerical metrics. Unknown references or implementation remain unknown. Prior canon and pause unchanged.


## 2026-12-13 — Frontier graphical fidelity extension (FID-HIVEFALL / HF-FRONTIER-001)
State: concept frontier, documentation authorized; no native implementation or release approval. Governing decisions [ADR-013–016](ADR.md). This extension specializes the outdoor Frontier, not the existing wet industrial experiment or canonical game. Owner feedback: recent dry mock-up feels more like HiveFall; earlier forest/outpost composition could remain, correcting excessive rain-like wetness. Ponds and waterfalls may be locally moist. Target: a scene that feels captured moments ago through a real photographic/cinema lens, rather than a poster. OLED demonstration inspires illumination and perceptual contrast; not a hardware purchase, copied demo or claim of matching panel output.

### Locked preservation and evidence
- Preserve all sections 1–6, original art hashes, Reptilian Hives / Veyr / Armed Forces, canonical progression, root authority, gameplay modes, HUD, input, and existing industrial weather contract. Veyr must not become franchise Predator/Yautja or a generic hunter reskin. No invented mission, unit, orb mechanic, faction anatomy, canonical color or structure from concept imagery.
- Retain forest/outpost composition, ecological depth and meaningful human scale where editing an existing concept. A moisture-only request changes material/environment response, not terrain/layout/camera/factions. Prior mock-ups and phone photo are conversation references, not engine captures or imported repo assets. Owner positive feedback is direction approval, not production art acceptance. Original binary references not independently reopened in this session; species-specific visual signoff remains open.
- Choose a landscape-oriented 16:9 camera-authentic still for next concept; near eye-height, one dominant localized luminous subject, natural vegetation, believable outpost, distant hive silhouette, restrained Veyr presence only if compatible with canon, localized pond/waterfall spray, otherwise matte dry surfaces. No promotional logo, fabricated stats or crowded HUD in the photographic pass. Keep approved gameplay HUD unchanged in runtime. No actual Canon metadata asserted.

### Graphics correlation contract — initial candidate parameters
| Domain | Candidate relationship / bound | Examination |
|---|---|---|
| Optical environment capture | 36 mm horizontal filmback; 28–35 mm lens, f/5.6–8; focus midground; horizontal FOV=2 atan(sensorWidth/(2 focalLength)) | 35 mm gives ~54.4 degrees; natural foreground/midground/background depth, no artificial wide-angle stretching |
| Optical subject capture | 50–85 mm lens, f/2.8–5.6; focus distance to subject, separate framing from environment | compare same scene; aperture/DOF not automatic exposure in UE; protect gameplay readability |
| Moisture | m in [0,1]; dm/dt=local spray + rain exposure + leaks - drainage - evaporation, clamped; no active rain in baseline; spatial masks by terrain/shelter | dry controls outside water influence; water is distinct material, not blanket gloss |
| Roughness | r=lerp(r_dry,r_wet,m), material-specific values; candidate dry soil 0.75–0.95, bark 0.65–0.9, leaves 0.45–0.8; calibrate wet endpoint per material | verify actual PBR inputs; no automatic metalness change; numbers are unmeasured starting values |
| Light | E approximately I cos(theta)/r² for unobstructed ideal point source; finite source and occlusion in renderer; emissive filament material plus verified nearby illumination | match source on/off at fixed exposure; no baked fake highlights or infinite reach |
| Atmosphere | transmittance T=exp(-integral sigma_t ds); sparse localized spray/dust, natural aerial depth | no uniform heavy fog or rain-like air; readable distant terrain |
| Color | scene-linear lighting → exposure → filmic output mapping → SDR/HDR target transfer; clamp/rolloff only at appropriate stage | retain highlight detail and plausible dark texture; no claim of HDR calibration from JPEG |
| Performance | 1080p/60 fps candidate, average 16.67 ms frame time; LOD/instancing, restrained dynamic lights, compare measured GI/shadow/reflection settings | real frame-time median/p95/p99, 1% low, peak VRAM, CPU/GPU timings; 100 actual units for scale promotion |

### Evaluation and execution
Freeze source revision, composition, camera, output resolution and lighting before comparisons. First isolate dry vs localized moisture with unchanged geometry; then source-on/off light response; then subject vs environment optical capture from the same world state. Record engine version, assets, exposure, view, quality settings, frame data and actual screenshots. CODE: functioning materials, local light response, camera properties, runtime and input regressions. PATTERN: owner examines immersion, dry/moist boundaries, plausible focus and material/lighting coherence, recognizable canon; reference unavailable stays unknown. PRESERVATION: no unrelated edits to composition or existing game/industrial scene, no franchise substitution, no promotion from generated art. All three gates must independently pass; >=80% measured representative first-attempt reliability for experimental promotion and zero critical preservation failures. Mock-up is a visual hypothesis; no score, FPS, renderer or real camera claim. Implementation remains untested.
Technical references consulted: https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-cameras-in-unreal-engine ; https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-depth-of-field-in-unreal-engine ; https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine ; https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-performance-guide-for-unreal-engine . Current docs may differ from installed UE; examine version before changes.
