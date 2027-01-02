# Two renders

[Measured results](results.md) · [Director’s copy](notes/README.md) · [Build the film](README.md) · [Run both tools](checks/README.md) · [3D source](seed/main.blood) · [Drawing measurements](../../docs/verification.md#motion-before-recovery)

A short film comparing [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) with [blooplabs-ai/rea-bloodshot](https://github.com/blooplabs-ai/rea-bloodshot). The audience should see the original, both exported drawings and the cost of making them before drawing a conclusion. A single example can explain the workflows. It cannot establish a universal speed or fidelity ranking.

This shot list and its sound cues belong to Seed. For another recording, use [Screen your own clip](README.md#screen-your-own-clip). That edit checks the input against both runs and derives playback lengths from the measured source.

## Source and treatment

The working subject is **Seed**, a new Bloop motion study. It exercises curved edges, occlusion, changing highlights and independent foreground motion. Both operators receive one identical silent, flattened movie. Neither gets its Blood source, mesh, poses, artwork, render cache or the other result.

For the requested studio intro, wait for the actual source video supplied for adaptation. A search result, thumbnail or resolution label is insufficient. Verify the file and the intended use before making or publishing a version of that scene. If supplied, make a fresh run with the same protocol and a new receipt. Never relabel Seed results as a test of another film.

Use [Kit Langton’s Bloodshot launch film](https://x.com/kitlangton/status/2136585471782457378) as a pacing reference. The picture-only stream used for the study is 37.5 seconds at 1920 × 1080 and 60 fps. It moves from paired counters through recognizable renders, a close visual comparison, a longer timing test and a quiet end frame. Borrow the change of scale and the time left for inspection. Build the type, shots, colors and sound from scratch. Keep reference footage, music and third-party audio out of the timeline.

## Edit plan

| Time | Picture | Sound |
| --- | --- | --- |
| 0–4 s | Begin inside a single Rex command. Pull back to two legible sessions. Identify both repositories in full. | One close key switch, a short relay response and a widening movement of air. |
| 4–8 s | Show the input at normal speed. Establish one memorable moment that reveals a mismatch later. | A switch releases the mechanism. Bearing noise follows the angular speed of the two rings. Match the seating impact to frame 74 of the source. |
| 8–12 s | Follow the two decompose and redraw steps. Label any compressed or reconstructed session view. | Separate left and right keyboard textures and one end stop. |
| 12–20 s | Give each output the same time, scale, background and crop at normal speed. Leave any visible defects in place. | Repeat the same foley at the same level, aligned to the reference clock. |
| 20–24 s | Run both together, locked to one clock. Keep names beside their own pictures. | A single centered pass, avoiding doubled transients. |
| 24–28 s | Hold the frame with the largest Bloodshot error. Push in on a matching crop of all three pictures. Keep the frame number and full-frame error on screen. | Inspection stop and decay. |
| 28–32 s | Show time to MP4, the median and range for each tool, the number of trials and the CPU set. Include label correction in the measured time when used. | Two short mechanical catches. |
| 32–36 s | Show mean absolute BGRA error, YUV structural similarity and a plain description of which picture was closer on this test. | Lighter mechanical responses, then room for the result to register. |
| 36–38 s | Echo the rings in the closing mark. Credit Bloop Labs and Bloodshot. | A soft lock and a quiet tail. |

Conform to the duration of a replacement input. For a longer film use equal-length excerpts with explicit source timecodes. Keep both complete outputs in the review folder. Keep the opening zoom continuous and ease out before viewers need to read a command. Omit unrelated terminal history, full machine paths, account details, access tokens and agent reasoning. No voiceover or music.

## Reproduce or start a new run

For this release, the [production snapshot](https://github.com/blooplabs-ai/rea-bloodshot/tree/543ea5242dffb3199ea2486a68eca87fed5fcc77) preserves the renderer used in the film. Use the recorded pair and the corresponding revision in [the results](results.md#run-conditions) for a replay. The [director’s notes](notes/README.md) are tied to the exact delivered MP4. Prepare another comparison from a fresh checkout of `main`. New runs get new receipts, frame scores and an independent approval.

[Rehearse with the built-in sample](README.md#try-the-whole-workflow-without-private-artwork) before committing to the full render. Use the [two-session run order](checks/README.md#run-in-two-rex-sessions) for a live demonstration.

## Operating procedure

1. **Freeze the source.** Keep the original read-only. Record SHA-256, stream count, width, height, pixel format, color tags, sample aspect, time base, every presentation timestamp and total exposure duration. Check black level, range, frame duplicates and visible artifacts. Audit the full-size picture for flashes before timing. Inspect the encoded comparison separately. Use an identical picture-only input for both tools. If a conversion is unavoidable, preserve the original and record the conversion and both hashes.
2. **Prepare two isolated sessions.** Run the reference from its own pinned checkout and uv environment. Build the local CLI using `./rea doctor`, `./rea setup` and `./rea stack`. Capture version output and a clean Git revision for each. Use fresh run directories, no learned corrections and identical compute limits. Warm tools once. Runs used to establish timing alternate order and run serially to avoid contention. Capture actual command receipts with Rex. Redraw sanitized portions of those receipts for readability.
3. **Run the automatic paths.** Use the same source digest. Record classification before intervention. Leave optional online services, speech, subtitles and music off. Keep any failed attempt and its log. If a tool declines the job, show the refusal as an automatic result. A manually routed pass is a separate scenario. Never substitute a source replay, a blank placeholder or a manually improved cut for an automatic output.
4. **Measure the workflow.** Record the elapsed time of each CLI process, including a correction command when used. Record repetitions, machine, processor limits, process memory and output sizes. Exclude installation, warmup, independent measurement and editing of this comparison film. Report wall elapsed time with run count, median and spread. The tools produce different formats and different amounts of work. Time the named CLI paths and identify those differences.
5. **Measure the pictures.** Decode both deliveries independently. Require matching dimensions, exposure count, start-relative timestamps and end time before scoring a pair. Record mean error and similarity across all frames and inspect each worst frame. Include the image encoding in the interpretation. Keep extracted plates, sampled cutouts, foreground layers, shape tracks and stored differences distinct. The Bloodshot import fits motion against source pixels and retains improvements. Use its first export before stored pixel corrections for the comparison. A lossless recovered master is a separate integrity control.
6. **Author the comparison.** Use the measured receipt for all displayed data. Drive both plates from one Bloodshot clock. Include an original title, full-frame examples and synchronized playback. Check the first frame, direction changes, points of contact, worst frames, each cut and the tail. Preserve apparent size and spatial alignment. Use frame-synchronized original stereo effects only.
7. **Review the encoded master.** Run Bloodshot scene lint and `./rea audit FILE --sound --strict`. Verify audio sample count, channel order, peak, loudness and playback sync. Check text at phone size, compare stills from the final encode with the authored shots, and inspect an out-of-order seek. Record exceptions and rerun failed checks. Preserve a checked master, both uncorrected outputs, the original input if shareable, the run ledger and SHA-256 list.
8. **Release separately.** Obtain approval on the exact export hashes and any external use of private repository names or footage. No test run uploads to a social account. Archive the source, dependencies and measurements with the approved export. Rebuild in a new directory and retain the last known-good bundle until the replacement passes.
