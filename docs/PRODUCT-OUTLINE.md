# HiveFall — Product outline and design gap register
2026-12-01. Design audit of docs/HIVEFALL.md and feature/animation ADR set. Existing requirements preserved; gaps include partially specified systems, not necessarily absent features. No implementation or testing/visual/audio production tasks here. Optional scope candidates require owner approval; no implied commitment to multiplayer, diplomacy, weather effects or other additions.

## P01 — Core rules
- [ ] CORE-01 match loop
- [ ] CORE-02 starting resources/units
- [ ] CORE-03 simulation speed
- [ ] CORE-04 pause
- [ ] CORE-05 root succession
- [ ] CORE-06 character death
- [ ] CORE-07 character switching
- [ ] CORE-08 surrender/restart
- [ ] CORE-09 victory/draw
- [ ] CORE-10 campaign versus skirmish

## P02 — Economy
- [ ] ECO-01 resource types
- [ ] ECO-02 starting quantities
- [ ] ECO-03 acquisition rates
- [ ] ECO-04 storage
- [ ] ECO-05 transport
- [ ] ECO-06 depletion
- [ ] ECO-07 unit costs
- [ ] ECO-08 construction costs
- [ ] ECO-09 research costs
- [ ] ECO-10 healing costs
- [ ] ECO-11 conversion
- [ ] ECO-12 refunds
- [ ] ECO-13 sharing
- [ ] ECO-14 delegated harvesting
- [ ] ECO-15 disruption/recovery
- [ ] ECO-16 rewards

## P03 — Infrastructure
- [ ] BASE-01 building registry
- [ ] BASE-02 durability
- [ ] BASE-03 build times
- [ ] BASE-04 prerequisites
- [ ] BASE-05 upgrade costs/times
- [ ] BASE-06 sockets
- [ ] BASE-07 turrets
- [ ] BASE-08 sentinel
- [ ] BASE-09 repair
- [ ] BASE-10 demolition
- [ ] BASE-11 replacement
- [ ] BASE-12 queues
- [ ] BASE-13 rally
- [ ] BASE-14 power
- [ ] BASE-15 forward bases
- [ ] BASE-16 supreme bases
- [ ] BASE-17 capture

## P04 — Production
- [ ] UNIT-01 production time
- [ ] UNIT-02 structure requirements
- [ ] UNIT-03 cap progression
- [ ] UNIT-04 lifecycle reservations
- [ ] UNIT-05 passengers
- [ ] UNIT-06 queue priority
- [ ] UNIT-07 refunds
- [ ] UNIT-08 reinforcement
- [ ] UNIT-09 dismissal
- [ ] UNIT-10 elite limits
- [ ] UNIT-11 root uniqueness
- [ ] UNIT-12 captured population
- [ ] UNIT-13 transport
- [ ] UNIT-14 interruptions

## P05 — Combat
- [ ] COM-01 weapon stats
- [ ] COM-02 assignments
- [ ] COM-03 accuracy/evasion
- [ ] COM-04 criticals
- [ ] COM-05 projectiles
- [ ] COM-06 splash
- [ ] COM-07 friendly fire
- [ ] COM-08 cover/elevation
- [ ] COM-09 shields
- [ ] COM-10 healing
- [ ] COM-11 ammo
- [ ] COM-12 switching
- [ ] COM-13 status stacking
- [ ] COM-14 poison/acid/burning/paralysis
- [ ] COM-15 suppression
- [ ] COM-16 air combat
- [ ] COM-17 underground combat
- [ ] COM-18 stealth
- [ ] COM-19 capture
- [ ] COM-20 kill credit
- [ ] COM-21 resistance
- [ ] COM-22 hazards
- [ ] COM-23 disengagement
- [ ] COM-24 simultaneous deaths

## P06 — Abilities
- [ ] ABIL-01 active
- [ ] ABIL-02 passive
- [ ] ABIL-03 costs
- [ ] ABIL-04 cooldowns/durations
- [ ] ABIL-05 eligibility
- [ ] ABIL-06 interruption
- [ ] ABIL-07 combinations
- [ ] ABIL-08 buffs/debuffs
- [ ] ABIL-09 auto/manual
- [ ] ABIL-10 root powers
- [ ] ABIL-11 supreme powers
- [ ] ABIL-12 counters

## P07 — Research
- [ ] TECH-01 dependency tree
- [ ] TECH-02 reactor accounting
- [ ] TECH-03 prerequisites
- [ ] TECH-04 192 upgrade effects
- [ ] TECH-05 costs/times
- [ ] TECH-06 concurrency
- [ ] TECH-07 cancellation
- [ ] TECH-08 reactor loss
- [ ] TECH-09 hybrid prerequisites
- [ ] TECH-10 hybrid costs
- [ ] TECH-11 campaign persistence
- [ ] TECH-12 skirmish progression
- [ ] TECH-13 farming limits
- [ ] TECH-14 rank retention
- [ ] TECH-15 immediate versus threshold power-up

## P08 — Orders
- [ ] CMD-01 formations
- [ ] CMD-02 squads
- [ ] CMD-03 spacing
- [ ] CMD-04 group speed
- [ ] CMD-05 target priority
- [ ] CMD-06 pursuit
- [ ] CMD-07 order priority
- [ ] CMD-08 queues
- [ ] CMD-09 patrol
- [ ] CMD-10 guard
- [ ] CMD-11 follow
- [ ] CMD-12 retreat
- [ ] CMD-13 reinforcement
- [ ] CMD-14 filters
- [ ] CMD-15 global/local
- [ ] CMD-16 coordinated abilities
- [ ] CMD-17 presets
- [ ] CMD-18 unreachable orders

## P09 — AI
- [ ] AI-01 economy
- [ ] AI-02 building
- [ ] AI-03 production
- [ ] AI-04 research
- [ ] AI-05 scouting
- [ ] AI-06 threats
- [ ] AI-07 defense
- [ ] AI-08 offense
- [ ] AI-09 expansion
- [ ] AI-10 composition
- [ ] AI-11 retreat
- [ ] AI-12 counters
- [ ] AI-13 personalities
- [ ] AI-14 difficulty
- [ ] AI-15 allies
- [ ] AI-16 neutrals
- [ ] AI-17 wildlife
- [ ] AI-18 fog
- [ ] AI-19 recovery
- [ ] AI-20 surrender

## P10 — World
- [ ] WORLD-01 terrain
- [ ] WORLD-02 traversability
- [ ] WORLD-03 ground/air/underground navigation
- [ ] WORLD-04 wall traversal
- [ ] WORLD-05 water
- [ ] WORLD-06 destructibles
- [ ] WORLD-07 doors
- [ ] WORLD-08 bridges
- [ ] WORLD-09 hazards
- [ ] WORLD-10 day/night
- [ ] WORLD-11 weather
- [ ] WORLD-12 movement modifiers
- [ ] WORLD-13 deposits
- [ ] WORLD-14 tunnels
- [ ] WORLD-15 permissions

## P11 — Ecology
- [ ] BIO-01 animal registry
- [ ] BIO-02 stats
- [ ] BIO-03 habitats
- [ ] BIO-04 respawn
- [ ] BIO-05 host matrix
- [ ] BIO-06 capture
- [ ] BIO-07 escape
- [ ] BIO-08 incubation
- [ ] BIO-09 sack rates
- [ ] BIO-10 cocoon vulnerability
- [ ] BIO-11 host death
- [ ] BIO-12 nodes
- [ ] BIO-13 tribes
- [ ] BIO-14 alien civilizations
- [ ] BIO-15 agents
- [ ] BIO-16 allegiance
- [ ] BIO-17 domestication
- [ ] BIO-18 rare hosts

## P12 — Territory
- [ ] TERR-01 boundaries
- [ ] TERR-02 neutral capture
- [ ] TERR-03 enemy capture
- [ ] TERR-04 contest timing
- [ ] TERR-05 conversion
- [ ] TERR-06 defense
- [ ] TERR-07 income
- [ ] TERR-08 recruitment
- [ ] TERR-09 abandonment
- [ ] TERR-10 recapture
- [ ] TERR-11 infestation
- [ ] TERR-12 supply/intelligence

## P13 — Campaign
- [ ] CAMP-01 narrative
- [ ] CAMP-02 36 objectives
- [ ] CAMP-03 primary/secondary
- [ ] CAMP-04 starts
- [ ] CAMP-05 enemies/triggers
- [ ] CAMP-06 unlocks
- [ ] CAMP-07 failure
- [ ] CAMP-08 checkpoints
- [ ] CAMP-09 tutorials
- [ ] CAMP-10 difficulty
- [ ] CAMP-11 scoring
- [ ] CAMP-12 challenges
- [ ] CAMP-13 rewards
- [ ] CAMP-14 replay
- [ ] CAMP-15 endings
- [ ] CAMP-16 army persistence

## P14 — Skirmish
- [ ] SKIR-01 maps
- [ ] SKIR-02 slots
- [ ] SKIR-03 starting tech
- [ ] SKIR-04 resources
- [ ] SKIR-05 neutrals
- [ ] SKIR-06 alliances
- [ ] SKIR-07 shared vision
- [ ] SKIR-08 assistance
- [ ] SKIR-09 team victory
- [ ] SKIR-10 FFA victory
- [ ] SKIR-11 alternative victory
- [ ] SKIR-12 handicap
- [ ] SKIR-13 time limits
- [ ] SKIR-14 spectator/AI-only
- [ ] SKIR-15 presets

## P15 — Recon
- [ ] INTEL-01 detection
- [ ] INTEL-02 LOS
- [ ] INTEL-03 main fog
- [ ] INTEL-04 sensors
- [ ] INTEL-05 stealth
- [ ] INTEL-06 underground
- [ ] INTEL-07 aerial
- [ ] INTEL-08 jamming
- [ ] INTEL-09 last-known
- [ ] INTEL-10 allied intel
- [ ] INTEL-11 abilities
- [ ] INTEL-12 identification

## P16 — Player experience
- [ ] UX-01 menus
- [ ] UX-02 new/continue
- [ ] UX-03 setup
- [ ] UX-04 pause/settings
- [ ] UX-05 encyclopedia
- [ ] UX-06 history
- [ ] UX-07 army management
- [ ] UX-08 production/research
- [ ] UX-09 save slots
- [ ] UX-10 results
- [ ] UX-11 achievements
- [ ] UX-12 accessibility
- [ ] UX-13 input conflicts
- [ ] UX-14 help
- [ ] UX-15 cheats

## P17 — Persistence
- [ ] SAVE-01 schema
- [ ] SAVE-02 restrictions
- [ ] SAVE-03 autosave
- [ ] SAVE-04 checkpoint restore
- [ ] SAVE-05 unlocks
- [ ] SAVE-06 evolution
- [ ] SAVE-07 research
- [ ] SAVE-08 custom match
- [ ] SAVE-09 replay
- [ ] SAVE-10 profiles

## P18 — Connectivity
- [ ] NET-01 offline
- [ ] NET-02 local
- [ ] NET-03 LAN
- [ ] NET-04 online
- [ ] NET-05 authority
- [ ] NET-06 lobby
- [ ] NET-07 reconnect
- [ ] NET-08 AI replacement
- [ ] NET-09 sync
- [ ] NET-10 resume
- [ ] NET-11 competitive rules
- [ ] NET-12 communication

## P19 — Narrative
- [ ] LORE-01 Reptilian origin
- [ ] LORE-02 Veyr objectives
- [ ] LORE-03 military organization
- [ ] LORE-04 chronology
- [ ] LORE-05 conflict
- [ ] LORE-06 natives
- [ ] LORE-07 characters
- [ ] LORE-08 hybrids
- [ ] LORE-09 geography
- [ ] LORE-10 endings

## Dependency order
1. Core match rules, economy, base, production, tech accounting.
2. Combat, abilities, ecology, territory, world and intelligence.
3. Orders and AI, then campaign and skirmish.
4. Player experience, persistence, narrative and connectivity scope (decide offline-first early).
## Conflicts to resolve
Historical campaign names/selection aliases vs latest faction identity; Mothership vs Overmind roster accounting; root death vs respawn/succession; manual harvesting vs delegation; reactor level 10 vs four upgrades; 100 unit cap vs eggs/reservations; 120x80 candidate vs full isolated expansion; main-view fog; kill power-up immediate vs rank threshold; conflicting control presets. Preserve owner decisions and mark proposed values. No code, merge or dispatch.
Total 281 design decision entries across 19 domains; not a completion metric.

## 5Ws — foundation checkpoint (2026-12-01)
Who: owner design authority; GPT specification and gap resolution; Meta scoped review only when authorized. What: resolve 281 cataloged decisions across 19 domains. When: beginning 2026-12-01, dependency ordered. Where: dev gameplay specifications, feature/animation content creation. Why: coherent product outline before implementation. Done: gap register and animation reference intake. Doing: foundation design. Next: core rules, economy, infrastructure, production, technology. No engineering cue, merge or dispatch.
## Foundation candidate FND-001 — proposed, not owner-approved closure
CORE-01/02: initialize independent root/HQ/five empty pads/resources/starter units; exact quantities pending. CORE-03/04: real time 1x, optional offline .5x/2x and paused order planning. CORE-05/06/07: preserve root survival rule; ordinary controlled character death transfers control to eligible survivor; root succession and no eligible survivor unresolved. CORE-08/09/10: surrender eliminates; restart resets mission, checkpoint restores state; team victory all opposing slots eliminated, FFA last survivor, simultaneous elimination draw in skirmish and player root loss defeat in campaign. Existing tested root/base predicates preserved; reconcile root-only elimination vs both root and base destruction before implementation. No checkbox closed until decision accepted. Economy candidate: common spendable resource abstraction with faction-specific biomass/quantum matter/supplies; manual F acquisition preserved, delegated collection candidate only; retain +250 hard enemy/+400 leader rewards, attribution pending. Atomic spend/reserve/refund; no negative resources. Infrastructure: HQ/root separate from pads, reserve full 15 footprint; finite attachment sockets; construction queue and rally points; costs/durations pending. Production: 100 actual units per participant ceiling, reserve slots for pending births/recruits to avoid overflow, release on cancellation/death; exact egg/passenger accounting pending. Technology: proposed reactor contributes 1 base + four upgrades = 5, two max reactors = 10; campaign unlock and research prerequisites both required; reactor loss policy pending. All new defaults candidates, not verified balance or implementation.

## FND-002 — Economy, infrastructure and production candidate (2026-12-01)
Status DRAFTED, not accepted or implemented. Owner said proceed in design sequence; no engineering cue inferred.
Standard skirmish: 800 primary resources, root + HQ + five empty pads, cap 100, zero reactor contribution. Reptilian 2 Drone/2 Runner; Veyr 2 Assimilator/2 Probe; military 2 Engineer/2 Rifleman. Campaign overrides allowed. Primary resources biomass/quantum matter/supplies. Manual F retained; delegated worker orders proposed. Wildlife small/medium/large/rare yields 25/60/120/200, standard mining/extraction delivery 50, cache 150, controlled resource settlement 60/min, hard enemy 250, leader 400. Host or extraction mutually exclusive full benefits; respawn limits pending.
Building roles (cost/build seconds/HP/armor): HQ replacement 1000/90/3500/60 subject to elimination; resource 150/20/650/15; infantry 200/25/900/25; reactor 300/35/1100/30; heavy 450/50/1500/40; shield 350/35/1000/30; recon 175/20/500/10; attachment 200/25/700/30; supreme 1500/120/4500/70. Faction names from canonical registry; recon Sensory Node/Quantum Scanner/Radar Station proposed. HQ/root and attachments separate from primary pads; attachment socket count pending. Resource+infantry+reactor costs 650, leaving 150. 
Production seeds cost/time seconds in canonical roster order (root exceptions): Reptilian Queen special royal egg only, cost 600/time 90 subject to succession; Hatchling 15/5; Runner 40/12; Drone 50/15; Warrior 90/20; Stinger 110/25; Burrower 130/30; Ravager 200/40; Phantom 180/35; Praetorian 300/55; Leviathan 450/70; Dragon 550/80. Reptilian values total lifecycle cost/time target excluding host search/travel; hatchling cost credited toward resulting breed, not double charged; actual stage split pending. Veyr Overmind 350/60; Probe 40/10; Assimilator 50/15; Infector 80/20; Stalker 100/25; Null Caster 130/30; Grav Walker 180/35; Mindweaver 190/40; Phase Lurker 220/45; Aegis 320/55; Void Engine 450/70; Ascendant 550/80. Military General root only, no routine production; Rifleman 40/12; Engineer 50/15; SEAL 90/20; Raider 110/25; Sniper 130/30; Heavy Gunner 180/35; Ninja 190/40; Android 280/50; Mech 380/60; Tank 450/70; Gunship 500/75. Supreme units each faction in canonical order 1200/120,1000/100,1600/150,1400/135 for Reptilian; Veyr 1100/110,1600/150,1200/120,1400/135; military 1200/120,1600/150,1000/100,1400/135. No routine Mothership production.
Queue proposal one active + four waiting per production structure, atomic resource/population reservation on enqueue, full refund waiting, 75% active voluntary cancellation, no refund on destruction; release reservation on cancellation/destruction. Reptilian eggs reserve only on committed viable production, not double count egg/hatchling/host/cocoon; precise 30-egg sack accounting pending. One root unique, 100 actual active units including root plus reservations cannot exceed 100; no weighted costs. Rally point and blocked spawn wait, no duplicate spawn. Infantry production requires HQ; reactor HQ; heavy requires reactor contribution >=3; supreme requires L12, two max reactors and hybrid prerequisites. Campaign unlock gates remain. Reactor upgrades proposed 150/200/300/450 cost, 20/30/45/60 seconds; contribution 1+4=5, two max=10. Unit upgrades proposed 75/125/200/300 cost and 15/25/40/60 seconds; exact effects and per-unit scaling pending. No automatic approval of numerical seeds. Resource storage, worker cycle rates, host stages, root replacement, building upgrade tiers, shield stats and socket counts remain open. 5Ws: GPT drafts for owner, economy/production foundations, Dec 1, dev outline, connect combat to strategy; next resolve remaining dependencies and detailed abilities. No checkbox closed or code changed.

## FND-003A — Reconnaissance specialization (2026-12-01)
Owner requests proceed with recon integration; design only, no established engineering cue. Preserve 48 archetypes and five initial selections per faction. Proposed direct possession of acquired eligible recon units; root remains independent. Runner/Probe/SEAL early recon; Phantom/Phase Lurker/Ninja L6 assassins; Void Wyvern/Phantom Sovereign/SPECTRE-X L12 supreme. Proposed detection metres/concealment percent/critical chance percent/critical multiplier: Runner 30/20/10/1.5; Phantom 35/65/25/2; Stinger 30/25/15/1.5; Burrower 25/50/20/1.75; Probe 45/20/5/1.5; Phase Lurker 40/70/25/2; Infector 35/30/10/1.5; SEAL 40/35/15/1.75; Ninja 35/65/25/2; Sniper 65/50/30/2. Concealment reduces ordinary detection radius; specialized sensors override, line of sight/fog still apply. Phantom venom 6/s for 5s cooldown 8s, cloak 10s cooldown25s, dash +50% speed 3s cooldown12s. Phase Lurker short teleport cooldown15s, neural slow25% cooldown12s duration pending, cloak12s cooldown30s. Ninja precision 1.75x cooldown10s, fictional disruptor 4/s for5s cooldown12s, cloak10s cooldown25s. Attack breaks cloak; existing 4s reentry delay and opening-hit proposal retained, critical/ability stacking unresolved. Proposed recon upgrades map existing four research slots, not extra mandatory tree; exact effects pending. RTS commands scout/track/ambush/disengage, direct mode possession preserves orders for other units. No real toxic substance details. 5Ws: owner requests viable assassin; GPT drafts mechanics; Dec1; dev; tactical diversity. Status DRAFTED; no numerical balance verified or backlog checkbox closed.

## Delegated design checkpoint — 2026-12-01
Owner authorizes reversible design decisions to improve user experience. Preserve established requirements; no engineering cue or release authorization inferred. Who owner/GPT; what complete design backlog; when Dec1; where dev; why player freedom, asymmetry, depth, accessibility, replayability and efficiency.
## FND-003B — Combat role registry (draft)
Format unit | primary role | signature active | passive. Existing stats and FND-003A abilities prevail. Names below are abstract gameplay concepts, not real-world tactics.
### Reptilian
- Queen | command | brood rally | regeneration
- Hatchling | infiltration | host attach | small profile
- Runner | scout | sprint | tracking
- Drone | logistics | harvest | carry bonus
- Warrior | assault | tail strike | ascension
- Stinger | ranged | acid volley | corrosion
- Burrower | subterranean | emerge ambush | seismic sense
- Ravager | siege | charge | structure bonus
- Phantom | assassin | venom cloak dash | concealment
- Praetorian | guardian | intercept | nearby protection
- Leviathan | artillery | acid barrage | splash
- Dragon | aerial | acid sweep | flight
- Apex Dragon | supreme aerial | acid storm | aerial endurance
- Void Wyvern | supreme assassin | concealed dive | tracking
- Tyrannox | supreme siege | seismic shock | structure resistance
- Hydra Prime | supreme support | regeneration field | multi-target attack
### Veyr
- Overmind | command support | neural rally | command aura
- Probe | scout | scan | flight
- Assimilator | logistics | extract | conversion
- Infector | controller | neural impairment | disruption
- Stalker | precision melee | phase lunge | tracking
- Null Caster | controller | null pulse | energy resistance
- Grav Walker | assault | gravity pull | heavy stability
- Mindweaver | controller | neural bind | psychic resistance
- Phase Lurker | assassin | phase cloak disruption | concealment
- Aegis | guardian | shield field | shield recharge
- Void Engine | siege | rift barrage | structure pressure
- Ascendant | aerial | energy sweep | flight
- Phantom Sovereign | supreme assassin | quantum cloak strike | sensor evasion
- Titan Overlord | supreme guardian | adaptive barrier | nanoarmor
- Void Reaper | supreme siege | phase rupture | displacement resistance
- Omega Hunter | supreme hunter | predictive mark | tracking
### Military
- General | command | rally support | command aura
- Rifleman | assault | focused fire | formation bonus
- Engineer | logistics | repair | construction
- Navy SEAL | scout | recon scan | mobility
- MARSOC Raider | assault | breach | resilience
- Sniper | marksman | precision shot | range
- Heavy Gunner | guardian | suppression | stability
- Ninja | assassin | precision cloak disruptor | concealment
- Android | assault | self repair | mechanical immunity
- Assault Mech | guardian | defensive stance | armor
- Battle Tank | siege | siege shot | structure pressure
- Gunship | aerial | air sweep | flight
- ARCHANGEL | supreme aerial | mode transform | mobility
- COLOSSUS | supreme siege | siege barrage | armor
- SPECTRE-X | supreme assassin | optical cloak strike | tracking
- JUGGERNAUT | supreme guardian | defense field | damage interception
Mothership separate root: phase deployment, surveillance, command aura; stats pending. Role counters: scout reveals cloak; guardian protects fragile specialists; siege counters structures but vulnerable to mobile assault; air requires eligible AA; controller disrupts but has limited damage; support vulnerable without escorts. No guaranteed hard counter. Active abilities use simulation cooldown, eligibility, range and interruption; no double damage. Default no friendly fire, optional skirmish setting; no critical multiplier stacking until explicit rule. 
## FND-004 — Research architecture candidate
Four ordered research slots per archetype, 192 total across 48; preserve named conventional upgrades. Research faction-wide for matching archetype, not per unit; new and existing units inherit effects; rank separate. One active research per reactor, queued research reserves resources; cancellation rules from production candidate. Reactor destruction pauses its research and reduces current tech contribution; completed research retained, new production requires current prerequisites, existing units remain usable. No automatic unlock on campaign level. Supreme prerequisites: L12, two max reactors, relevant conventional upgrade paths, supreme production structure; exact hybrid recipe and all individual effects pending. Building upgrades I–V separate from reactor contribution and unit research. 
## FND-005 — Ecology and territory candidate
Wildlife states idle/forage/flee/defend/captured/dead; bounded habitat population and respawn only outside active combat/visible area; host consumption unique. Reptilian lifecycle sack→egg→hatchling→host→exit→burrow→cocoon→breed+node; no duplicate resource/population credit. Reserve slot at committed birth, transfer reservation across lifecycle; uncommitted eggs inert inventory, active hatchling counts as unit, conversion replaces rather than adds slot. Host death interrupts unless completed exit; exact durations pending. Neutral settlement states neutral/contested/controlled/disabled; proposed capture requires eligible unit within radius and no hostile contest, progress pauses under contest; faction-specific infest/assimilate/occupy; no automatic main-base victory credit. Resource settlement yield remains FND-002 candidate. 
## FND-006 — Command and AI candidate
Order priority explicit player > queued > stance > idle; emergency retreat only if enabled. Stances passive/defensive/aggressive/guard/stealth/hold fire; formation loose/line/wedge/column with collision-aware spacing, group speed slowest eligible member unless split. AI uses same economy, fog, tech and population rules; difficulty changes planning cadence, priorities and reaction delay rather than hidden resources by default. Strategic economy/defense/expansion/offense states; tactical target selection by threat, role and reachable distance. Neutral wildlife independent. Offline single-player first; no online promise. 
## FND-007/008 — Match and UX candidate
Skirmish 2–8 slots, team/FFA, AI difficulty, starting resources/tech presets, optional neutrals; default root/base victory predicate preserved pending conflict resolution. Campaign missions independent starting armies by default, unlocks persist; optional objectives reward resources or score, not substitute victory. Pause allows planning; resume executes orders. Encyclopedia exposes stats, counters, host requirements and upgrade dependencies; match results include resources, losses, kills, objectives, assisted flag. Save versioned state and separate settings; no cloud requirement. Optional features remain candidates. No checkbox closed solely on drafting; no code, asset or dispatch changes.

## FND-007A — Owner requirements: expansive maps, scarcity and timed campaign (2026-12-01)
Owner requires Halo Wars/AVP Extinction-like battlefield scope, free exploration within accessible mission map until objective completion, progressive resource scarcity discouraging stagnation, fast completion awards and generous mandatory mission deadline. Late objective completion permitted but mission fails for exceeding deadline; no campaign unlock or timed award. Proposed map dimensions metres: tutorial/local facility 120x80, small 400x400, medium 800x800, large 1200x1200, massive 1600x1600, supreme 2000x2000. These are HiveFall candidates, not measured reference-game dimensions. Preserve earlier facility as local zone; validate traversal, expansion footprints and density. No forced linear route except authored objective/access prerequisites; no bypass campaign unlocks. Proposed renewable recovery multiplier by elapsed fraction of deadline: [0,.25) 1, [.25,.5) .85, [.5,.75) .65, [.75,.9) .45, [.9,1] .25, overtime .15. Finite deposits deplete via use; no confiscation of stockpiles, no retroactive reduction of earned rewards, no arbitrary despawn of existing hosts; bounded respawn and viable alternative resource paths. Apply scarcity symmetrically to AI and player; avoid compounding modifiers unintentionally. Mission clock authoritative simulation elapsed time, pause excluded, speed changes simulation rate not deadline; save/reload preserves clock and timeout latch. Proposed fast award and deadline minutes by mission level 1–12: 15/40,20/50,25/60,30/70,35/80,40/90,45/100,50/110,55/120,60/135,65/150,75/180. Per-map tuning required; not verified balance or reference-game timings. At or before deadline valid objective completion passes; after deadline irrevocable timeout failure for that attempt, continue exploring/fighting in overtime, show failed status and allow objective completion for practice, no progression unlock or speed award; restart/checkpoint available, restored checkpoint restores its recorded clock, no reset on ordinary save/load. Fast award at or before fast threshold only with valid victory and no cheats; standard pass otherwise; optional non-power cosmetic/medal rewards to avoid snowball, exact rewards pending. Warn at 50/75/90% and deadline, show countdown and fast target; no forced termination at timeout. Skirmish timer optional; scarcity configurable there. 5Ws: owner specifies exploration/time pressure; GPT drafts map and clock rules; Dec1; dev product outline; strategic momentum and replayability. Supersedes earlier standard 120x80 map candidate only, not facility layout. No implementation, merge or dispatch; dimensions, rates and times provisional.

## FND-009 — Dual first-class gameplay specification (2026-12-01)
Owner requires complete RTS and third-person design, neither secondary. Every campaign objective and essential economic, production, research, reproduction, territory and combat action accessible independently in either mode; live switching optional. Preserve existing controls and ADR-ANIM-006. One simulation, authoritative tick, entity IDs, orders, resources, RNG, fog, mission clock, scarcity, objectives and saves. No switch grants time, visibility, resources, damage, invulnerability or cancels orders. 
### Immersive Command
Character-centered follow/orbit/zoom/obstruction correction; world-fixed WASD, JKLI camera translation, Q/E rotation, F contextual interaction, Shift+T Queen transformation preserved. Independent cursor and tactical orders while moving. Species-specific sprint, flight, climb, burrow, dash, phase, vehicle movement; only eligible actions. Manual aim/lock/contextual target selection, primary/secondary/abilities, cooldowns and attack intervals same as RTS. Direct input overrides controlled unit movement order only when intentional; other orders continue; on release return to configured stance, no automatic resume of canceled order. Character switch to eligible owned active unit, root remains independent; death fallback to eligible survivor or strategic view if none; no resurrection. Companion wheel and groups support follow/guard/attack/patrol/retreat/recall, independent remote construction, production, research, harvesting and lifecycle commands. No proximity requirement for remote orders except actual unit interaction execution. Camera obstruction never reveals hidden enemies. HUD controlled unit HP/abilities/status, target info, squad commands, resources/pop/tech, objectives/timer, minimap top-right, remote management panels. 
### Strategic Command
Elevated pan/orbit/zoom/focus, independent camera bounds and bookmarks; WASD pan, JKLI/QE retained, selection single/box/same-type, groups, queued orders, contextual move/attack, explicit attack-move, patrol/guard/retreat, formations, rally, worker assignment, multi-structure production, research, pad construction/repair/demolition, reproduction host selection, territory capture, abilities and sensor-gated minimap orders. All direct-only interactions have semantic order equivalents (F harvest/interact, Shift+T transformation, host attach, flight/burrow, teleport, targeted abilities); same eligibility/range/cost/time. HUD selection/group panel, contextual commands, queues, research, resources/pop/tech, objectives/timer, minimap top-right. No global enemy visibility from camera height.
### Shared mode contract
Proposed Tab/R3 switch; preserve separate camera poses, selected group, controlled unit, pending orders, stance and timers. On entering immersive choose eligible selected unit or last controlled survivor; if none remain RTS with explanation. Switching never pauses clock unless explicit pause; tactical pause offline both modes. Same target validation, damage, cooldown, pathing and resource costs. Manual aim uses same weapon rules; no exclusive damage bonus. RTS orders execute through unit AI; direct input uses same action validators. Independent remappable keyboard/controller profiles and blank layouts; existing ADR presets retained, exact new primary/secondary/aim bindings pending conflict resolution. Accessibility aim assist candidate only, same rules; no mandatory mode switching. Shared map with sector streaming and navigation independent of camera; no simulation loss outside render radius. Full save records active mode and both camera contexts; replay records semantic commands. Mode-specific tutorials teach same objectives; mission clock and awards identical. 5Ws owner requires parity, GPT drafts complete functional contracts, Dec1, dev and feature/animation, player choice and usability. Status DRAFTED; exact bindings, traversal tuning, UI wireframes, full action parity matrix and runtime implementation pending. No merge or dispatch.

## FND-010 — Species-specific interactive tutorials (2026-12-01)
Owner requires hands-on tutorials modeled on Halo Wars and AVP Extinction. References: https://www.shacknews.com/article/56022/halo-wars-interview-ensemble-on (developer describes progressive selection/movement/combat then base and special abilities); https://www.gamesdatabase.org/Media/SYSTEM/Microsoft_Xbox_360/Manual/formated/Halo_Wars_-_2009_-_Microsoft.pdf (base/economy/upgrade menus); https://gamingalexandria.com/ps2/Aliens%20Versus%20Predator%20Extinction/Aliens%20Versus%20Predator%20Extinction%20-%20Manual.pdf (basic/advanced and three faction tutorials, bestiary, host lifecycle). Borrow instructional structure only, original IP and scripts. Entry campaign→selected character→perspective→optional tutorial→L1; standalone replay and skip; no campaign time limit or resource scarcity during guided lessons, optional timed final practice separate from campaign. Shared reusable modules basic movement/camera/interface, selection or direct aim, combat, special ability, survival, economy, infrastructure/research, army control, recon, independent exercise. Each step demonstrates, prompts current remapped binding, validates semantic simulation event and resulting state, feedback, repeat/skip/checkpoint; no button-only success, no forced mode switching. RTS teaches selection/groups/orders and ability equivalence; immersive teaches world-fixed movement, aim, independent cursor and remote management. Training isolated resources, units, unlock overrides scoped to tutorial, no campaign rewards or progression bypass, restore clean campaign state. Reptilian initial modules Queen egg sack/lifecycle/command, Runner speed/scouting/evasion, Warrior melee/ascension, Ravager heavy/charge/structures, Dragon flight/aerial support; shared full lifecycle egg sack→host→exit→burrow→cocoon→emerge/node. Veyr five initial slots pending legacy selection reconciliation; design module themes recon, precision, neural disruption, phase traversal, advanced tech, shared extraction/assimilation/shields/Mothership. Military General command/reinforcement, SEAL recon, Raider assault, Ninja fictional stealth/precision/disengage, Android self-repair; shared mining/construction/defense. All 48 archetypes eventually receive optional practice drills keyed by registry, including acquired assassins/supremes, not 48 bespoke maps. Initial 15 selections x 2 perspectives =30 logical onboarding paths, shared modules and three reusable training environments. Final independent exercise uses real action rules, protects root, collects resources, builds, uses selected specialty and defeats practice opponent; no mandatory perspective switch. Optional hints progressively reveal, restart step on failure; completion per character/perspective/module stored separately, no penalty for skip. Suggested basic 5–8 min, faction 8–12, specialty 3–5, final 5–10; no mandatory clock. Exact fixtures, dialogue, Veyr selection mapping, input bindings and acceptance tests pending. 5Ws owner request, GPT drafts, Dec1, dev, teach actual gameplay. No runtime code or release.

## FND-010A — How to Play competency and instructional completeness
Owner clarifies comprehensive novice-oriented tutorial must transfer basic functional understanding to independent gameplay. Curriculum: orientation/objectives, controls, HUD, species attributes, combat/counters, survival, economy/scarcity, construction, production/population, technology, army orders, exploration/fog, territory, mission deadlines/awards/failure, persistence. Each module explains what/why/how/when, demonstrates, guides semantic action, gives contextual feedback, then independent application. Distinguish observed action success from inferred understanding; no claim of learning without player evaluation. Shared competency objectives for both modes with mode-specific input and selected-species examples. Final independent scenario requires interpret HUD, gather and spend, produce or reinforce, use specialty, issue army order, defend root, navigate and complete objective; timer/scarcity taught in optional isolated practice, not mandatory guided lesson. Failure feedback identifies unmet objective and offers replay, hints or skip; no mandatory pass gate to campaign. Main menu How to Play includes interactive tutorials, searchable reference, controls reflecting remaps, faction/species encyclopedia, glossary and contextual help toggle; accessible in pause menu without advancing simulation. Progressive disclosure: basic first, advanced optional; avoid long forced reading. Proposed acceptance: every essential semantic action mapped to lesson or reference in both modes, all 15 initial selections covered, 48 practice modules, no mandatory switch, novice usability evaluation before claiming efficacy. Preserve FND-010; no runtime implementation or release. Owner requirement logged Dec1; additional reference/feedback design is delegated candidate.

## FND-011 — RTS minimap navigation and mission discovery (owner requirement, 2026-12-01)
Prioritize RTS controls and fixed-world movement. Shift or a controller button accelerates camera only, without changing unit speed, unit direction, selection or fog; preserve separate camera poses. Tactical minimap supports direct pan/drag and movement orders. Red triangle marks mission area; red square defines discovery trigger; actual friendly unit entry reveals objectives, not camera entry. Yellow squares denote authored special-interest locations without revealing their contents. Map should correlate all units, bases, construction pads, terrain and resources to their world positions, subject to fog: friendly assets known, current unit vision bright, previously explored dim, unexplored black, hostile dynamic positions hidden outside authorized visibility. Known authored mission/interest markers remain visible through fog as navigation aids. Main-view fog/sensor/LOS rules and multi-unit vision remain separately unresolved. Initial implementation greybox-04-recon: 2.5× boost, standard gamepad L3 plus right-stick pan, minimap left click/drag pan and right click order, Center Unit button, prototype 20m radius, 20x20m mission discovery square, local grid routing and state-driven objective text. Numerical values/bindings are reversible design choices. See ADR-011 checkpoint for actual tests and limitations; not full RTS or complete mission system. No new assets or renderer migration.

### FND-011 clarification — non-occluding map symbology
Owner requires hollow marker outlines rather than solid symbols: mission triangle and discovery square, interest squares, friendly units/infrastructure and detected hostiles must not obscure underlying tactical terrain. Retain fog and discovery conditions; filled terrain shading is not a marker.

### FND-011 refinement — camera axes and ownership-gated group selection
Owner requests the successful TowerFlow-style camera controls: camera movement must remain intuitive on screen after orbit, without flipping directional keys. Distinguish screen-aligned camera translation (W/I forward on screen, D/L right, A/J left, S/K back) from world-fixed direct character WASD. Retain Shift/controller acceleration, separate poses, fog, outlined markers. Small 12 CSS-pixel cursor; tap closest friendly unit, hold to expand hollow selection radius, release selects eligible living player units only, Shift additive. Three-Warrior squad is an RTS test fixture, not campaign starting roster approval. Reference art remains visual target; procedural geometry pass does not meet final visual fidelity.

### FND-009/010 owner clarification — possession and visual presentation
Choose strategic or immersive gameplay at initial entry; strategic selection can hand control to any eligible owned entity, camera centers it; preserve shared simulation and RTS camera pose. First-person optional in direct context (V proposed), including egg lifecycle control with no locomotion until hatch. Context-specific action UI rather than permanent right-side controls; minimap remains top right. Resource-gated egg hatch/host/burrow/cocoon/emergence, no arbitrary transformation bypass. Maintain existing tutorial/campaign design; current single-sector entry is test harness not full selection sequence. Visual fidelity and anatomy required: see ADR-ANIM-011 and transformer/visual-contracts.json. No acceptance based on placeholders.
