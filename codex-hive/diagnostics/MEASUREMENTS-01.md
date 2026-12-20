# Remote viewer diagnostic 01 — qualification withheld

2026-12-20 · Reference repository revision 70a025be91c2471f24b571f5f97c1a9fe4e83703. Evidence only. The viewer, traces and test implementation remain private. No Unreal execution or deployment.

## Decision

13 of 16 candidate runs cleared the timing and paired regression checks. Three failures block promotion. In the fixed workload, concurrent runs had 71.864 and 56.196 ms stalls. With adaptive resolution, the first combined run looked acceptable at 15.414 ms p95 across 120 samples but reached 19.884 ms p95 over the last 40, after the missing map returned. That result shows why a single passing percentile cannot establish recovery.

|Matched workload|p95 ms before → after|Late /960|Mean active pixels|
|---|---:|---:|---:|
|565 × 318 fixed|14.653 → 11.819|26 → 5|179,670 → 179,670|
|Adaptive|15.484 → 12.680|34 → 19|220,633 → 245,066|

## Cause and correction

The reference computed the same reflection factor repeatedly across a row. The candidate computes it once per row and reuses the buffer. It also splits baked from procedural surface shading, moves invariant shading terms outside the inner loop and changes face iteration and swaps. The adaptive controller is unchanged. Mean fixed reflection time fell from 312 to 113 microseconds and mean surface time from 7,455 to 5,229 microseconds. Changes were tested together. Their individual effects cannot be inferred precisely.

The two fixed candidate stalls spent 68.746 and 54.388 ms in the surface loop. The main thread consumed approximately 70.283 and 52.409 ms CPU across those frames. No recorded GC event overlapped either interval. Scheduling alone is unlikely to explain them. The earlier 81.016 ms event lacked stage evidence and remains unattributed. One adaptive candidate frame spent 19.254 of 43.557 ms submitting pixels. Further tests must separate runtime compilation, drawing and canvas work before assigning a deeper cause.

The independent checker rejected stale audio in silent runs. The harness had retained the last warm-up or previous mix buffer. Both channels now reset before every leg. Preliminary batches were discarded, and both suites were rerun. No application playback fault is inferred from this harness error.

## Scope and method

Linux x64, Node 24.24.0, @napi-rs/canvas 0.1.100, GCC 14. Two policies × two repetitions × four conditions × two versions × 120 unpaced poses = 3,840 measured samples. Order reversed for repetition two. Each table row below compares the previous adaptive viewer with the candidate using the same pose sequence. The fixed test forces both to the same resolution. The adaptive test uses the same controller on a nominal 1280 × 720 viewport.

Map loss withholds lighting map 3 for 80 poses then restores it. Concurrent work mixes 400 stereo samples per pose and launches a separate analyzer at pose 30 against a recorded 216-frame input. Its expected 27 late samples and exit 1 were checked. CPU overlap was not measured directly. Combined applies both conditions. Timing includes pose, resizing, buffers, surfaces, floor and ceiling, reflections, canvas submission, overlays and optional audio mix. Output hashing, trace processing, display, physical audio and most subprocess management are excluded. Readback may affect subsequent work. Compare within each policy only.

A timing failure means p95 above 16.667 ms overall or during the final 40 poses, any sample above 50.001 ms, more late samples or a higher p95 than its paired baseline. These engineering thresholds do not estimate field reliability. All outcomes below include stalls.
## Fixed


|Run|p95 ms|Late /120|Candidate max ms|Open timing checks|
|---|---:|---:|---:|---|
|Normal 1|10.397 → 7.891|1 → 0|8.927|clear|
|Map loss 1|13.787 → 12.361|3 → 0|15.890|clear|
|Concurrent 1|15.520 → 12.522|5 → 2|71.864|stall|
|Combined 1|13.537 → 11.451|1 → 0|14.235|clear|
|Normal 2|11.521 → 10.109|0 → 0|14.822|clear|
|Map loss 2|11.184 → 10.797|2 → 0|13.070|clear|
|Concurrent 2|15.239 → 12.550|3 → 1|56.196|stall|
|Combined 2|19.157 → 12.643|11 → 2|18.688|clear|

## Adaptive


|Run|p95 ms|Late /120|Candidate max ms|Open timing checks|
|---|---:|---:|---:|---|
|Normal 1|15.387 → 10.441|5 → 5|39.094|clear|
|Map loss 1|16.179 → 12.489|5 → 1|19.679|clear|
|Concurrent 1|14.973 → 11.823|3 → 2|29.234|clear|
|Combined 1|17.396 → 15.414|7 → 4|43.557|last 40|
|Normal 2|14.845 → 14.306|5 → 4|42.925|clear|
|Map loss 2|15.309 → 12.451|3 → 2|22.033|clear|
|Concurrent 2|15.048 → 11.322|3 → 0|13.031|clear|
|Combined 2|14.303 → 13.084|3 → 1|18.518|clear|


## Verification and limits

- Code — two byte-identical native builds, 37 oracle checks each. Independent Python and native sample summaries agreed for all 32 legs. Recorded replay rejected silent-buffer, duration, image and stereo corruption plus nine evidence faults and three timing faults. Replay exits 1 for open findings.
- Pattern — all 16 paired p95 values improved. Individual stalls and post-recovery timing remain blockers. A check limited to full-run p95 would have accepted all 16 candidates.
- Preservation — 960/960 fixed RGBA hashes and 1,920/1,920 paired stereo buffer hashes matched, including silence. No adaptive image identity claim. Both viewer versions passed simulated DOM checks with all maps and with a failed decode, including navigation, idle, gallery and audio orientation. Route validation covered 2,201 samples and eight damaged inputs. All 19 relay tests passed.
- Unverified — hardware display cadence, mobile and Windows runtime, actual acoustic output, GPU paths, production deployments, long-duration resilience and other studio systems. These checks run in the private diagnostic tool. This report does not establish a hosted CI gate.

Private capture SHA-256 fingerprints for comparison with retained originals

- Fixed `9b9a574c3f26867de65f1633db494c1e9bf12773412767e5baab5d8a54c85f34`
- Adaptive `f6ed52a4c6465e60f5324f2a82bf7788bccbb3063139e21efb88ca723313b59c`
