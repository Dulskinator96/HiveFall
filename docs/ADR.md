# HiveFall — Architecture decision record
Iteration HF-RC-001 | 2026-12-01 | dev

## ADR-001 — Preserve and port before redesign
Status: accepted for prototype. Preserve original archive and UI; repair eight bindings and separate browser persistence from Meta-only actions. Alternative: regenerate entire game; rejected because it risks approved design and source fidelity. Current portable preview syntax-checked only. Verify reproducible build, 15 unique asset mappings, 3x5 selection flow and visual comparison. Publication requires asset provenance/rights review.

## ADR-002 — Browser-first 3D vertical slice
Status: proposed implementation path. Evaluate Three.js/WebGL with optimized meshes, independent state, input, camera, simulation and renderer; no framework migration without evidence. Alternatives: continue DOM projection (insufficient for genuine 3D), Godot native first (larger preservation/port cost). Preserve world-fixed WASD, JKLI, Q/E, mouse/scroll and F. Lit main view plus tactical visibility; main-view fog and reactor accounting remain unresolved. Gate: real geometry/depth/collision, movement, combat, economy, independent enemy and state-driven mission outcome. Placeholder geometry explicitly labeled. Owner reviews visual quality at completion.

## ADR-003 — Free dev preview
Status: proposed, not deployed. Static site from dev, reproducible dependency lock and build, dist output; Render candidate, GitHub Pages alternative. Browser-local save only; no backend/credentials required for this slice. Gate: rights-cleared assets, successful build, browser smoke, deployed revision and HTTPS URL verified. No paid resources or merge to main.

## ADR-004 — Owner-triggered recursion
Status: accepted per owner instruction. Follow collaboration/RECURSION.md; game MD and ADR first, Meta 5Ws second, receipt inspection third, then integration/test/refinement and evidence. Scope external receipts to HiveFall. Do not assume autonomous execution. Fresh issue preferred to stale Markdown. Preserve decisions/history; classify proposed, implemented, tested and verified separately. Owner final verification.

## ADR-005 — Verify Meta return transport before engineering
Status: accepted per owner correction, 2026-12-01; supersedes ADR-004's independent-work fallback until relay gate passes. GitHub issues/dev carry dispatch and canonical decisions; authorized Gmail carries Meta's responses. GPT validates receipt against issue task ID and challenge, then reviews source/evidence and writes accepted changes to dev. No public email address, secrets, unauthenticated write endpoint, or claim of autonomous execution. Alternative: shared Google Drive document if Gmail send genuinely unavailable. Existing HF-META-004 issue #2 is the minimal test; no redundant experiment. Delivered receipt, not a preview/draft, is required. Self-addressed email demonstrates delivery, not cryptographic agent identity. Pause gameplay implementation and hosting until return path verified.

### ADR-005 verification update — 2026-12-01
PASS for Gmail return transport: actual delivered HF-META-004 message independently read; correct challenge, issue URL and intended recipient. Self-reported Meta origin is not cryptographic agent authentication. Owner directs project receipts to be archived after capture; label HiveFall Collaboration, retain searchable mail, no deletion. Future scoped review must search archived as well as inbox messages; do not archive unrelated email. No Gmail filter or background automation configured. Relay hold lifted; design issue #3 remains pending. No source or deployment approval inferred from email delivery.
