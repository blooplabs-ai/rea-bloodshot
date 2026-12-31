# The Jump Test

A 31-second 4K film made in [Bloodshot](https://github.com/anomalyco/bloodshot) and a second, continuous comparison of all 766 input pictures. Each half of the uncut film shows one full output at 1920×1080. Everything on the timer is the first automatic drawing. The hand-directed [3D performance](../friendship/) is a separate film.

## Choose a cut

| Cut | Duration | Format | What it shows |
| --- | ---: | --- | --- |
| The Jump Test | 31 s | 4K60 and 1080p60 | The race, both stages, memory, motion and every frame’s error |
| Vertical | 12 s | 1080 × 1920 at 60 fps | The ratio on the first frame, both clocks, all eight times and two tests of the animation |
| Uncut | 25.53 s | 4K30 | Every original frame interval, both first renders side by side |

The [vertical cut](source/sprint.blood) has its own camera, text placement and sound mix. Both edits show the same source frames on both sides during the jump, the arrival of the other lamps and the lighting change. The [panel check](checks/alignment.py) reads the encoded 4K, HD, vertical and uncut movies independently. It compares the image areas against the original timed files at offsets of up to two source frames. Its timing test uses only the panels that contain motion.

See the [release notes](release.md) for the exact shot times, file sizes, picture and audio checks, and [SHA-256 checksums](evidence/downloads.sha256).

## Watch the comparison

The opening uses identical crops on frames 159–248. The counters use the same source ordinal on both sides. The pullback shows the abbreviated command names in two illustrated Rex windows. The bars race on a shared time axis. A moving highlight follows the three rows of the breakdown. The light behind the readouts stays on a separate layer from the measured movies. The graph uses a square-root vertical scale to keep both the smaller errors and the endpoint spikes visible. At 20.9 seconds the film magnifies a 128×96 region of the actual vector export from frame 213 and separates the fills for inspection. At 26.1 seconds the edit holds frame 698 for 1.6 seconds to show the largest Rea Video error next to the input and Cels. The uncut comparison plays the full fade at original speed.

Open `Compare.html` locally for a [frame inspector](checks/view.py). Press **Play** to watch both drawings on one clock. **Loop jump** repeats frames 159–248. Use **¼×** to inspect the landing. Scrub the error plot or step one frame at a time with the arrow keys. Zoom uses an identical crop on both sides. The player waits for both frames to decode before it advances. Slower devices may play below 30 fps. WebP previews are 960×540. Every metric uses the 4K outputs. The file works offline and contains no source movie. Packaging checks every embedded preview container and the exact measurements in the page against the data that drove the film.

All effects are generated in Blood, including the lamp hinges and landings, the terminal switches, the mechanical timer and the final latch. The soundtrack contains no audio from the reference.

## Release benchmark

[Rea Bloodshot 2b66ea2](https://github.com/blooplabs-ai/rea-bloodshot/commit/2b66ea22ac99e4798afb9e2ee42a2cf8c9898348) used [Bloodshot 0644528](https://github.com/anomalyco/bloodshot/commit/06445288c85eda4ed9cca72636174b2d3c7916fc) and Blood 0.0.26. The baseline used an unmodified [JuneYaooo/rea-video fc2879f](https://github.com/JuneYaooo/rea-video/commit/fc2879f92e7392311aa312bbba2fe5c1a7c30362). Both tools received one silent lossless H.264 input, 766 frames at 3840 × 2160 and 30 fps. The input came from the supplied lamp animation. The [summary](evidence/comparison.json) records its SHA-256 digest.

![Time to first MP4 and mean pixel error, stock Rea Video versus Cels](evidence/results.webp)

### Time to the first automatic MP4

| Workflow | Run 1 | Run 2 | Run 3 | Run 4 | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rea Video | 191.74 s | 206.73 s | 157.81 s | 135.72 s | 174.775 s |
| Rea Bloodshot Cels | 32.25 s | 35.17 s | 30.28 s | 30.37 s | 31.310 s |

The difference between medians was **143.465 s**. Even the slowest Cels run (35.17 s) finished before the fastest Rea Video run (135.72 s). Cels used **82.1% less elapsed time**. The ratio of unrounded medians was **5.58×**. The clock in the film rounds this to 5.6×.

The [eleven job records](evidence/runs.json) include a routing pilot and one warm-up per tool, all excluded from the medians. The measured pairs ran sequentially, alternating which tool went first. Both sides ran on logical CPUs 2–5 of a shared Linux AMD EPYC VM. Other builds and exports used the remaining CPUs. Timing varied with load. The [first series](#first-series) measured 4.48×. The [second series](#replication-before-the-crop-fix) measured 4.08×. The film uses the series on the fixed engine. All twelve measured runs per tool produced the same respective MP4 bytes.

| Stage or cost | Rea Video | Rea Bloodshot Cels |
| --- | ---: | ---: |
| Median import and fit | 31.380 s | 9.945 s |
| Median draw and encode | 142.805 s | 21.640 s |
| Median CPU time | 326.575 s | 91.765 s |
| Highest recorded process RSS | 1.92 GiB | 2.54 GiB |
| Silent first MP4 | 2.24 MiB | 5.20 MiB |
| Mean absolute BGRA error, 0–255 | 6.0791 | 0.9743 |
| Mean YUV SSIM | 0.97364 | 0.99693 |

Separate stage medians can sum to a different value than the median total. CPU time adds user and system time across both stages, then takes the median over four runs. RSS is the highest single process measurement reported by GNU time. The editable Cels project includes a 113.45 MiB geometry file and a small exposure sheet. On average, 88.7% of the 32 × 32 tiles kept their previous fills after the opening frame.

Rea Video ran its offline `decompose` and `code-remake` commands with the automatic scene classification. The baseline skipped remote vision, surveys, text and speech recognition, audio separation, packaging and self-comparison. Cels ran `./rea cels` and `./rea draw-cels`. This is a specialized 2D workflow for a fixed camera. It fits colored rectangles and updates changed tiles. Rea Video builds scene elements instead. The two projects give an editor different kinds of control. Neither side received a hand-edited label or a corrective pass. Both output H.264 at CRF 18 within the same four-CPU affinity mask. Their x264 defaults differed. The bitstreams report six encoder threads for Rea Video and twelve for Cels. Setup, source normalization, independent scoring, sound effects and the production of the comparison film are outside the clock.

### What changed on screen

Cels reduced the mean absolute difference from the input by **83.97%**. Its [frame error](evidence/frames.csv) was lower on 722 frames, tied on 44 and higher on zero. Excluding frame 698, the biggest stock miss, still gives an 83.68% reduction. During the jump alone the reduction was 74.01%.

The [motion test](evidence/motion.json) compares adjacent pictures from frame 159 through 248 in the same 864 × 1440 crop. It counts a change when at least 0.25% of the pixels change by 12 or more luma levels. The source changed on 71 of the 89 transitions. Cels matched all 71 with zero extra transitions. Rea Video matched zero. The counts stayed the same at thresholds of 8 and 20. This measures visible movement. It cannot distinguish every pose or recover a 3D rig.

For a stricter check, we also asked whether **the same pixels got brighter or darker together** on each transition. The [pixel test](checks/pixels.py) covers every pixel of the crop across all 89 transitions, including those below the area cutoff. A match requires both the input and the output to rise by the threshold, or both to fall by it, at the same location. There is no tolerance for a shift in space or time.

| Luma threshold | Source changes | Drawn by Cels | Matched by Cels | Matched by Rea Video |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 5,077,276 | 5,038,957 | 4,881,753 (96.1%) | 0 |
| 12 | 4,297,611 | 4,241,065 | 4,111,980 (95.7%) | 0 |
| 20 | 3,014,733 | 2,965,672 | 2,866,043 (95.1%) | 0 |

At the middle threshold, 97.0% of changes drawn by Cels matched the input. Rea Video had four changed pixels across the 89 transitions. None matched. See the [per-transition intersections](evidence/overlap.json) and [per-frame counts](evidence/motion.json). The count treats a change at the same location on two successive transitions as two events.

The [isolated replay](evidence/replay.json) reconstructed all 766 frames from the two project files without the original video or a network connection. The MP4 matched the timed output byte for byte. The score measures how closely the drawing approximates the source.

### General workflow check

For a [separate check](evidence/control.json), both tools ran `decompose` and `code-remake` once, offline, on the same four CPUs. Rea Bloodshot’s general scene workflow took **1,125.04 s** (1,050.40 s to decompose and 74.64 s to draw). Stock Rea Video took **404.53 s**, longer than any of its four measured release runs. This is one observation per tool on a shared host. Neither result enters the Cels medians. The general Bloodshot output matched the [first control](evidence/first/control.json) byte for byte.

The speed and motion gains on this shot come from choosing Cels for the job. Cels reuses unchanged fills between frames. For a scene graph, camera controls or a rig, use a different route and benchmark that task separately.

### Check on newer upstream versions

On 30 December we tested [Rea Video 52d2e0a](https://github.com/JuneYaooo/rea-video/commit/52d2e0a2007272dc565961aba6fd198feba99139) and [Bloodshot 703ceeb](https://github.com/anomalyco/bloodshot/commit/703ceeb2ac3c89e744568c4c7d412f71bfa07610). We started with a clean copy of 2b66ea2 and changed only `tests/REA_VIDEO_REV` and `scripts/BLOODSHOT_REV`. The [two receipts](evidence/upstream.json) record the local test tree, tool revisions, exact command arguments, CPU set and library hashes.

**Both first MP4s were byte-identical to their release counterparts.** The geometry and scene evidence matched too. This was one output check per tool on a shared host. Rea Video took 507.37 s and Cels took 31.25 s. System CPU time during the stock encode was particularly variable, reaching 495.71 CPU seconds in this check. These runs do not enter the film’s medians. The released comparison uses the tested engine and baseline versions listed above.

## Replication before the crop fix

The second set ran on [Rea Bloodshot be4accf](https://github.com/blooplabs-ai/rea-bloodshot/commit/be4accffe1be7b562ab60f4fc521a46b3b720eb4) with [Bloodshot 9be9c1b](https://github.com/anomalyco/bloodshot/commit/9be9c1b008b9f858e079470298a2df0077ae06f1). It used the same input, stock checkout, CPU allocation and command lines as the first set. The [eleven receipts](evidence/second/runs.json) include the routing pilot and both warm-ups. The [frame scores](evidence/second/frames.csv) and [motion measurements](evidence/second/motion.json) match the first series byte for byte.

| Second series | Run 1 | Run 2 | Run 3 | Run 4 | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rea Video | 142.80 s | 147.19 s | 144.95 s | 145.95 s | 145.45 s |
| Rea Bloodshot Cels | 37.45 s | 36.32 s | 35.02 s | 31.09 s | 35.67 s |

The [median speed ratio](evidence/second/comparison.json) was **4.08×**. Elapsed times varied on this shared machine. Keep the series separate when quoting speed.

One unrelated upstream test failed on this build. In the Linux CPU path tracer, an unaligned crop could give different floating-point results from the full image during denoising. The seven crop tests passed with [the upstream fix](https://github.com/anomalyco/bloodshot/blob/06445288c85eda4ed9cca72636174b2d3c7916fc/src/linux/trace/filter.c#L9-L13). Cels uses flat fills. We moved to that fixed build before running another general workflow control.

## First series

The first set began on [Rea Bloodshot 049ab2f](https://github.com/blooplabs-ai/rea-bloodshot/commit/049ab2fb9a0ec6d42dfe292842b1330227986070) with [Bloodshot bff3b01](https://github.com/anomalyco/bloodshot/commit/bff3b01c24acaa8564f964c62149c5c6db4de633) and [Rea Video fc2879f](https://github.com/JuneYaooo/rea-video/commit/fc2879f92e7392311aa312bbba2fe5c1a7c30362). The engine changed while the jobs were running. These [timings](evidence/first/runs.json) stay together under their original pin.

| First series | Run 1 | Run 2 | Run 3 | Run 4 | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rea Video | 127.87 s | 126.28 s | 128.57 s | 128.10 s | 127.985 s |
| Rea Bloodshot Cels | 28.89 s | 29.38 s | 28.22 s | 27.90 s | 28.555 s |

The median speed ratio was **4.48×**. Rea Bloodshot saved 99.43 seconds on this clip and used more peak memory, 2.53 GiB versus 1.92 GiB. The [summary](evidence/first/comparison.json) includes the memory cost, file sizes and timing per stage. The [frame measurements](evidence/first/frames.csv) and [motion counts](evidence/first/motion.json) are independent of timing.

In a [separate control](evidence/first/control.json), Rea Bloodshot’s general `decompose` and `code-remake` workflow took 1,076.76 seconds once and Rea Video took 204.62 seconds once. That drawing had the same hash as the earlier automatic lamp attempt. Removing the old dependency preserved the result. The speed and motion gains come from using the Cels algorithm for this type of animation. Neither single-run timing enters a median.

## Reproduce

Start with the [specific AV1 upload](../friendship/README.md#preserve-the-time-base). Set `UPLOAD` to its local path. The normalizer removes the audio and checks that the decoded pixels and presentation times match the input used in the [earlier experiment](../friendship/results.md). Keep the source, project, SVG, scene detail sample, renders and media-derived data private. The source movie is omitted from Git. Timing requires the pinned [Rea Video checkout](../two-renders/checks/) and the local host packages in the [command guide](../../docs/commands.md). Install `fonts-noto-mono` for the terminal face. Inter Tight is included under its OFL license.

Run the following in the checkout root using four available CPUs. The first command set creates a fresh comparison. To use a pre-existing checked run, start at `prepare`. Use a fresh destination for every stage.

```sh
export REA_VIDEO_ROOT="$PWD/../rea-video" REA_PAIR_CPUS=2-5
./rea setup
./rea stack
./tests/paired --check
(
    root=$PWD
    . ./scripts/environment
    films/friendship/checks/normalize "$UPLOAD" target/jump-input
)
./tests/paired-run target/jump-input/Friendship.mp4 target/lamp-trials all --cels
films/head-to-head/render prepare target/lamp-trials target/jump
films/head-to-head/render film target/jump
films/head-to-head/render proof target/jump
films/head-to-head/render short target/jump
films/head-to-head/render package target/jump target/jump-delivery
```

The [preparer](checks/report.py) reads the time receipts and every frame measurement. It matches preview hashes, reconstructs the [fixed-region test](../friendship/checks/jump.py), then reads the actual SVG fills. [The scene](source/main.blood) refuses to use these titles if the measured outcome changes. Preparation checks the mix and render plan before sealing the inputs. Each render verifies the seal twice. The [packager](checks/package) verifies packet clocks, stream-copy integrity, audio and the decoded render. An independent [panel check](checks/alignment.py) crops the final side-by-side movie and compares both halves against the corresponding automatic MP4 at five offsets. The check requires mean luma error under three and worst-frame mean error under six. Moving panels also have to match best at zero offset. Identical holds cannot establish a unique frame number. The 1080p review file is a high-quality downscale of the 4K master with its AAC packets copied intact.

The 31-second edit uses stereo AAC at a target of 384 kbps. At 256 kbps one impact reached −0.6 dBTP on decode. The higher rate kept the same integrated loudness and restored the original −1.9 dBTP peak on the independent meter. Each delivered file must pass both the native audit and an FFmpeg EBU R128 check of the decoded soundtrack. The independent check requires at least 1 dB of true peak headroom. Both loudness measurements appear in the delivery record.

The [full command arguments](../../tests/paired_summary.py) include the reference tool’s offline flags. They disable multimodal services, speech, OCR, stems, packaging and other optional analysis. The stock mode runs offline `decompose` and `code-remake` with no label overrides. The Rea Bloodshot mode runs [`cels` and `draw-cels`](../../docs/cels.md). Both use their own reconstruction algorithms and H.264 CRF 18. Their color conversion, threading and project formats differ. The comparison is specific to this animated shot. Camera motion, textured live footage and pixel recovery call for different choices.

## Inspect the originals

The [exporter](checks/bundle.py) creates `First-Renders.zip` with both silent, unmodified MP4s and their measurements. `Cels-Project.zip` contains the exact timed drawing and exposure sheet. Unpack it beside the repository and run `./rea draw-cels ../take -o proof` from the checkout to replay the whole film without the source. The separate `Flight.svg` is the individual illustration shown in the close-up.

Open `Verification.zip` for the time receipts, `frames.csv`, pixel motion in `overlap.json`, encoded panel comparisons and decoded sound and picture checks. `delivery.json` lists the SHA-256 digest of each deliverable, including the individual movies and the optional vertical cut. Run `sha256sum -c SHA256SUMS` from the delivery directory to recheck it locally.

The optional `short` command renders the vertical edit. Packaging includes it when a sealed vertical render exists. `Cover.png` shows the actual jump. `Results.png` is a media-free Bloodshot still using the same medians and error scores as the film.

## Check the comparison without the upload

Put `First-Renders.zip` and `Uncut-Comparison-4K.mp4` in the same directory. Include any of the three `The-Jump-Test-*.mp4` edits you want to check. Set `CUTS` to the directory and run this from the repository root on Linux with FFmpeg and uv. The first run needs the two Python packages or a populated uv cache.

```sh
uv run --no-project --no-config --python /usr/bin/python3 \
    --with numpy==2.6.0 --with opencv-python-headless==4.14.0.94 \
    python -IB films/head-to-head/checks/verify_cut.py "$CUTS"
```

The [download check](checks/verify_cut.py) compares both MP4s in the ZIP with the sizes and SHA-256 digests in [the timed run](evidence/comparison.json). It uses FFprobe to check every video timestamp and duration at 30 fps for the uncut comparison and 60 fps for the edits. It decodes the drawings, reads both sides of the full comparison and checks the matching regions in any included edits. For each view with measurable motion, it injects six faults in memory. The [alignment check](checks/alignment.py) must identify shifts of one and two source frames in either direction and reject a freeze and a swapped input. Files on disk stay unchanged. Only the full production check also examines panels showing the private source.

## Rebuild without access to the reference

Use [the isolated replay check](checks/replay) on the Linux build that produced the trials. It needs `bwrap` from the optional `bubblewrap` package. Normal drawing and movie packaging work without it.

```sh
films/head-to-head/checks/replay target/lamp-trials/cels-1 target/isolated
```

The check validates the drawing, encoder and Rea binary against the first measured receipt. It runs `draw-cels` in a fresh mount and network namespace with the runtime, two read-only project files and an empty output directory. The reference movie and the user’s home directory are absent. After rendering, the parent compares the new MP4 with the measured one byte for byte. A separate build directory can be given as the third argument.

## Editing the film

- [Timeline and input checks](source/main.blood) own the beat positions and validate the medians, frame errors, motion counts and picture clocks.
- [Edit](source/edit.blood) selects the synchronized playback windows. [Design](source/design.blood) uses the same vector lettering and camera primitives as [Two Renders](../two-renders/source/glass.blood).
- [Rex and timing](source/race.blood), [instruments](source/instruments.blood) and [the magnified cel](source/inspect.blood) draw the benchmark graphics programmatically.
- [Sound](source/sound.blood) uses the [original procedural lamp effects](../friendship/source/foley.blood). Cue times and the clock release depend on the edit and measured speed ratio.
