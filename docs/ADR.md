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
