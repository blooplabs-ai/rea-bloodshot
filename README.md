# Rea Bloodshot

Rebuild a local video, edit its timing and verify the result frame by frame. Written in [Blood](https://github.com/anomalyco/blood) and rendered entirely with [Bloodshot](https://github.com/anomalyco/bloodshot).

[First render](#first-render) · [Upstream](#follow-bloodshot-upstream) · [Install the skill](#install-the-skill) · [Edit an animation](#rebuild-an-animation) · [Benchmarks](#what-the-tests-show) · [Architecture](#how-a-take-works) · [Commands](docs/commands.md) · [Configuration](#configuration) · [Tests](#reproduce-the-checks) · [Troubleshooting](#troubleshooting)

[![Four frames from Transit. An orbit, moving bars, a disc behind a grille and a red closing frame.](docs/transit.png)](examples/transit.blood)

*Transit* is the four-second film included in this repository. You can [draw it, rebuild it and check all 96 frames](#run-the-included-example) without a video download, a model or a service account.

- **Read a film.** Find cuts, inspect motion and change shot boundaries in a [local review page](docs/production.md#edit-the-cuts).
- **Redraw animation.** Turn a fixed-camera clip into [editable color fills and an exposure sheet](docs/cels.md). Change a hold or export a frame as SVG.
- **Recover a master.** Keep the first drawing, restore the detail it missed and [compare decoded pixels and timestamps](#what-exact-means).
- **Direct a scene.** Author 2D graphics, [3D meshes](examples/fold/), camera moves and sound effects in Blood. Check the [encoded movie](#production-handoff) before delivery.

On [one 4K animation](#what-the-tests-show), the Cels workflow reached the first automatic MP4 in **31.31 seconds**. Stock [Rea Video](https://github.com/JuneYaooo/rea-video) took **174.78 seconds**. The 5.58× ratio applies to that clip and workflow. Cels used more memory. Rea Bloodshot’s general reconstruction was slower in a separate test.

## First render

### 1. Prepare an Ubuntu host

The tested setup is **Ubuntu 24.04 on x86-64** with current APT indexes, including Universe. A software Vulkan driver works. Allow room for the toolchain, build cache and lossless video. The first install and demo used about 1.7 GiB for the local build and cache on the test host. Large takes need more [working space](docs/production.md#storage-and-migration).

```sh
sudo apt-get update
sudo apt-get install \
  build-essential ca-certificates curl git gzip jq patch pkg-config tar unzip util-linux xz-utils \
  fontconfig libcairo2 libedit2 libharfbuzz0b libicu74 libpng16-16t64 libxml2 libzstd1 \
  libvulkan1 mesa-vulkan-drivers libwayland-client0 libwayland-cursor0 libx11-6 libx11-xcb1 libxkbcommon0
```

This installs host tools, runtime libraries, font support and the software renderer. Package resolution was checked with APT in simulation mode. Installation on a bare OS was **not verified**. Skip this step if the [host requirements](docs/commands.md#host-and-packages) are already met.

### 2. Install from the checkout

```sh
git clone https://github.com/blooplabs-ai/rea-bloodshot.git
cd rea-bloodshot
./rea --help
./rea doctor
./rea setup
./rea stack
```

Help and the local prerequisite check work offline before installation. Setup downloads pinned tools below `target/` and uses a per-user compiler cache. Run it as your normal user. The core workflow needs no database, environment file or credentials. Access to a private checkout requires a GitHub account with read permission.

A successful stack check prints these identifiers and constructs a native mesh.

```text
Bloodshot source 06445288c85eda4ed9cca72636174b2d3c7916fc
blood 0.0.26 (#9278c48e, store vintage #33f2e756)
Bloodshot mesh verified. 2145 vertices.
```

### Follow Bloodshot upstream

[anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) is the upstream renderer. On a clone of [Bloop Labs’ repository](https://github.com/blooplabs-ai/rea-bloodshot), setup adds a fetch-only `upstream` remote and keeps `origin` for Rea. Forks can opt in with [the same helper](scripts/link-upstream). It preserves existing remotes.

```sh
./scripts/link-upstream
git remote get-url upstream
git fetch --no-tags upstream dev
```

Fetching lets you [review engine changes](docs/commands.md#upstream) without changing [the build pin](scripts/BLOODSHOT_REV). Rea and Bloodshot have separate Git histories.

### Install the skill

```sh
./scripts/install-skill
```

This optional command links [the skill](skills/rea-bloodshot/SKILL.md) to `~/.agents/skills/rea-bloodshot`. Run it again after an upgrade to migrate the former `rea` link from this checkout. Reload your client’s skills if needed. The CLI also works on its own.

Use **`/rea-bloodshot`** in clients with slash commands, or **`$rea-bloodshot`** in Codex. For example, after running the demos below, try this prompt.

```text
/rea-bloodshot Rebuild target/Transit.mp4 as editable cels. Hold frame 12
for an extra half-second. Render a silent MP4 and verify the new frame count.
```

### Run the included example

Run these four commands from the root of the checkout. Give each run fresh output names.

```sh
./rea demo --render target/transit.rgb.mov --backend ffmpeg
./rea remake target/transit.rgb.mov -o target/first-take
./rea verify target/transit.rgb.mov target/first-take/master.mov
./rea frame target/first-take 0 -o target/first.png
```

This renders [Transit](examples/transit.blood), rebuilds it as a take in `target/first-take/`, verifies the master and writes `target/first.png`. A **take** is the project directory containing the picture clock, drawing, review files and any corrections.

```sh
jq '{exact, matched_frames, timing_errors}' target/first-take/verification.json
```

Expect `{"exact":true,"matched_frames":96,"timing_errors":0}`. Open `target/first-take/report.html` in a browser. Select the third shot, then drag **Wipe** over the grille and inspect the amplified difference. Check the first drawing separately from the recovered master.

### Rebuild an animation

```sh
./tests/quickstart --keep-transit target/Transit.mp4
./rea cels target/Transit.mp4 -o target/art
./rea draw-cels target/art -o target/proof
./rea cel-svg target/art 12 -o target/frame-12.svg
./rea audit target/proof/drawing.mp4 --delivery > target/proof/audit.json
jq '{passed, frames: .picture.frames, warnings: .picture.warning_count}' target/proof/audit.json
```

The first command runs the example in a temporary directory and keeps a compressed test clip. The next commands draw a silent MP4, export a still as editable rectangles and check the encode. Expect 96 frames and zero warnings. Open `target/proof/drawing.mp4` and `target/frame-12.svg`.

**Make a real edit.** Give frame 12 half a second more screen time at 24 fps. The original sheet stays intact.

```sh
mkdir target/hold
cp target/art/fills.bin target/hold/
jq '.exposures[12] = 13' target/art/sheet.json > target/hold/sheet.json
./rea draw-cels target/hold -o target/retimed
jq '.frames' target/retimed/quality.json
```

The result has **108 frames**. The new sheet shows that pose 13 times in total. Both drawings use the same `fills.bin`. [Edit colors and timing](docs/cels.md#editing) in the sheet to change the movie. An SVG edit affects only that illustration.

### Review and edit

```sh
./rea survey target/Transit.mp4 --scrub -o target/survey
./rea decompose target/Transit.mp4 --measure-only --preview -o target/first-drawing
./rea code-remake target/first-drawing -o target/replay --preview
cmp target/first-drawing/drawing.mp4 target/replay/drawing.mp4
```

Open `target/survey/cuts.html` to inspect the boundaries at frames 0, 24, 48 and 72. The last command succeeds silently when both automatic previews have identical bytes. [Import a revised cut list](docs/production.md#edit-the-cuts) or [reuse an authored timeline](docs/production.md#reuse-the-authored-timeline) for the next take.

### Make an original film

```sh
./rea direct examples/original --test
./rea direct examples/original --render lesson.mp4 --backend ffmpeg
./rea audit examples/original/lesson.mp4 --delivery > target/lesson-audit.json
```

This tests and renders the [original example](examples/original/) and checks its final frames. The film runs inside its own directory, so the output path is `examples/original/lesson.mp4`. Only compile trusted Blood source. For a separate project, copy the example first and follow the [authoring guide](docs/commands.md#make-an-original-film).

## Choose the smallest useful output

| What you need | Start with | Inspect |
| --- | --- | --- |
| Cut list or script reference | `survey`, optionally `--marks-only` | [Shot book](docs/production.md#read-the-shot-book), `VIDEO.md` or timing alone |
| Editable flat animation | `cels` then `draw-cels` | `sheet.json`, `fills.bin` and a silent `drawing.mp4` |
| Estimate the cost of recovery | `decompose --measure-only` | `report.html` and estimated correction sizes |
| Preview while importing | `decompose --measure-only --preview` | [First drawing](docs/production.md#review-an-uncorrected-mp4) for even-sized, square-pixel, constant-rate clips |
| Verify a replay without corrections | `code-remake --preview` | `quality.json` and a fresh MP4 |
| Editable take with recovery data | `decompose` | `scene.json`, key pictures, masks and corrections |
| Compare against the initial scene | `code-remake` | `base.mov` and `quality.json` |
| Restore authorized audio | `remake --sound` then `verify --sound` | Recovered master, PCM, channel count, sample rate and offset |
| Change selected frames | `timeline`, `drive` or `render --patch` | [Editable timeline](docs/commands.md#take-it-into-bloodshot), [text](docs/commands.md#edit-recognized-lettering) or [tracked replacement](docs/timed-patch.md) |

For your own video, replace `target/Transit.mp4` with a local path. Use fresh destinations. Keep the full take private. Key pictures, fill programs, corrections, review pages and audio can reproduce the source.

```sh
./rea help cels
./rea help decompose
./rea help audit
```

Each command shows the accepted options for that stage. The [command guide](docs/commands.md) covers the full CLI, including captions, models, sound, [review files](docs/commands.md#review-and-edit) and [preview choices](films/two-renders/results.md#optional-preview-during-import).

## What exact means

**The first drawing** shows what the reconstruction inferred. It can contain shapes, moving cutouts, mesh deformations and selected images. `exact_before_detail` counts frames it matched on its own. Cels makes an approximate drawing from colored rectangles. It has no recovery stream.

**The recovered master** adds compressed corrections for detail the first drawing missed. `verify` decodes the result and checks picture values and presentation times against the reference. Supported YUV and high-depth sources also get native sample checks by default. A measurement-only take needs a new import to recover detail.

A passing result applies to the checked files, decoder and environment. It says nothing about the original encoder bytes, hidden surfaces, original authoring layers or how convincing an intentional edit looks. [Read the checks and exclusions](docs/commands.md#what-exact-means).

## What the tests show

[![The Jump Test. Median time to first 4K render on one 766-frame animation. Rea Video took 174.78 seconds and Rea Bloodshot Cels took 31.31 seconds.](films/head-to-head/evidence/results.webp)](films/head-to-head/)

### The Jump Test

Both tools received the same silent 3840 × 2160 animation, 766 frames at 30 fps. We timed import through the **first automatic MP4** on four logical CPUs in a shared Linux VM. Four measured pairs ran in alternating order after warm-up. The comparison edit, sound design, manual work and recovery are outside this clock.

| Measure on this clip | Stock Rea Video | Rea Bloodshot Cels |
| --- | ---: | ---: |
| Median elapsed time | 174.775 s | 31.310 s |
| Mean absolute BGRA error, 0–255 | 6.0791 | 0.9743 |
| Mean YUV structural similarity | 0.97364 | 0.99693 |
| Matched changes in the jump region | 0 of 71 | 71 of 71 |
| Highest process memory | 1.92 GiB | 2.54 GiB |
| First silent MP4 | 2.24 MiB | 5.20 MiB |

Cels saved **143.465 seconds** at the median and reduced mean pixel error by **84.0%**. It did well here because the camera stayed still and 88.7% of tiles across subsequent frames could reuse earlier geometry. Earlier series measured 4.48× and 4.08×. The [general workflow control](films/head-to-head/#general-workflow-check) went the other way. In a separate single run per tool, Rea Bloodshot took 1,125.04 seconds and Rea Video took 404.53 seconds.

[All timings and methodology](films/head-to-head/#release-benchmark) · [766 frame scores](films/head-to-head/evidence/frames.csv) · [Verify a download](films/head-to-head/release.md#verify-a-download) · [Compare both tools on Transit](films/two-renders/checks/#try-both-on-transit)

```sh
uv run --offline --no-config --no-project --python /usr/bin/python3 python -IB films/head-to-head/checks/receipts.py
```

This checks stored measurements, digests, stage ordering and headline arithmetic without the private movie. It needs [uv](https://docs.astral.sh/uv/) and Python 3.12 on Ubuntu. To time new footage, follow the [paired run instructions](films/two-renders/checks/).

<details>
<summary>Other comparisons and where the method struggles</summary>

| Test | Result and scope |
| --- | --- |
| [Earlier lamp test](films/friendship/results.md) | Before Cels, both automatic drafts missed the jump. Rea Video took 153.88 s and Rea Bloodshot took 971.25 s at the median. [Two hand-keyed versions](films/friendship/#second-directed-render-and-sound) restored the timing. |
| [First exports](films/two-renders/results.md) | On a four-second 4K shot, Rea Video took 32.49 s. Rea Bloodshot took 132.46 s with 83.7% lower mean BGRA error. Rea Bloodshot finished first on the smaller Transit example. [Inspect the largest misses](films/two-renders/results.md#inspect-both-misses). |
| [Cut detection](docs/verification.md#nine-production-films) | Rea found 94 of 97 labeled cuts on the exact frame, with 9 extras. Rea Video found 83 with 15 extras. Five of nine films informed tuning. |
| [Gradual edits](docs/verification.md#gradual-edits-and-shot-boundaries-29-december-2026) | All 22 gradual edits landed within one frame of the labeled midpoint on a 66-clip development set. |
| [Tracking](docs/verification.md#motion-before-recovery) | Across 7,488 development frames, camera and foreground changes lowered mean error from 5.23 to 4.49. Keys rose from 624 to 629, estimated storage grew 1.7% and sampled similarity fell slightly on 2 of 66 clips. |
| [Recovery](docs/verification.md#controlled-inputs) | The first drawing matched 779 of 1,248 controlled frames. All 1,248 matched after recovery. On [The Last Light](docs/verification.md#restoration-and-intentional-edits), only 11 of 3,660 matched before correction. |

</details>

Rea Bloodshot independently implements the local workflow in the [Rea Video CLI guide](https://github.com/JuneYaooo/rea-video/blob/fc2879f92e7392311aa312bbba2fe5c1a7c30362/docs/en/cli.md). All 31 reference command names have Blood entry points. [Options, formats and capabilities differ](docs/coverage.md). Read the [timing records](docs/verification.md#timing) alongside the quality checks.

## How a take works

Bloodshot runs the film clock, 2D and 3D drawing, motion and sound design. FFmpeg handles codecs and independent measurements. [Follow a frame into Bloodshot](docs/commands.md#take-it-into-bloodshot).

```text
rea                  CLI entry point and local tool selection
src/                 Blood application and offline review templates
scripts/             compiler, pinned renderer, native libraries and adapters
examples/            small runnable films and editable scenes
films/               full productions, comparisons and measurement records
skills/rea-bloodshot/  optional agent instructions and launcher
tests/               generated fixtures, integration checks and benchmark drivers
docs/                command, production, engine and verification guides
target/              local builds and example outputs, ignored by Git
```

```text
Local movie → presentation clock
              ├─ survey → shot boundaries → local review → revised cuts
              ├─ cels → sheet + fills → draw-cels → silent MP4
              └─ decompose → scene + optional corrections → render → master

Reference + master → verify            Encoded movie → audit
```

1. **Read in presentation order.** The [reader](src/import_reader.blood) and [clock](src/clock.blood) keep timestamps in stream ticks. Frame numbers start at zero. A frame rate alone cannot describe a variable-rate input.
2. **Choose boundaries.** [Cut detection](src/cuts.blood) proposes shots. [Review](src/review.blood) applies decisions tied to the source. The start belongs to the shot and the end belongs to the next one.
3. **Choose a representation.** For Cels, the [fitter](src/cels.blood) splits 32-pixel tiles into color fills. The [replay code](src/cel_replay.blood) updates geometry even on a skipped exposure. For general takes, the [scanner](src/scan.blood) looks for camera motion, keys and foreground layers.
4. **Measure the drawing.** [Bloodshot draws the scene](src/scene.blood). [Rea records](src/proof.blood) how each picture differs from the input. [Corrections](src/detail.blood) restore residual changes only on a recoverable take.
5. **Edit and export.** The [timeline](src/timeline.blood) can carry a project into Bloodshot. [Shot jobs](src/job_run.blood) rebuild affected parts. [Delivery](src/delivery.blood) draws the master, [verification](src/verify.blood) compares the decoded result, and [the audit](src/audit.blood) checks a viewing copy on its own.

### Project files

| Record | Relationship to the movie |
| --- | --- |
| [`sheet.json` and `fills.bin`](docs/cels.md#what-the-drawing-contains) | Cels links geometry by SHA-256. `exposures[i]` sets the repeat count for source picture `i`. `inks` remaps paint colors. Both files suffice for replay. |
| [`breakdown.json`](src/proof.blood) | Source and clock hashes identify a take. `shots` holds the ranges. `frames[i]` stores time, source and base hashes, error and correction size. |
| [`review.json`](docs/production.md#edit-the-cuts) | Reviewed shot starts, keys and notes use source frame indices. Reimport the decisions into a new take. |
| [`scene.json` and `film.blood`](docs/commands.md#take-it-into-bloodshot) | General reconstruction with associated keys, masks and any stored corrections. Keep the full directory together. |
| [`verification.json` and `report.html`](docs/commands.md#what-exact-means) | The machine verdict and the human review. Keep both with the approved output. |

## Installation and limits

| Component | Verified selection | Role |
| --- | --- | --- |
| [Blood](scripts/BLOOD_VERSION) | [0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26) | CLI and film compiler with matching standard store |
| [Bloodshot](scripts/BLOODSHOT_REV) | [0644528](https://github.com/anomalyco/bloodshot/tree/06445288c85eda4ed9cca72636174b2d3c7916fc) | Scene clock, meshes, rendering, audio and verification |
| [Linux dependencies](scripts/native-linux) | Clang 20, wgpu-native 29.0.1.1, FFmpeg 8.1.4 | Native compilation, graphics and codecs |
| [Optional adapters](scripts/studio/requirements.lock) | Python 3.11 environment managed by uv | Additional local analysis and interchange |

Rea has its own Git history. [Setup](scripts/prepare-bloodshot) archives the upstream pin, stages its package snapshot and applies a [compatibility patch](scripts/blood-0.0.26.patch) to a build copy. Seeing Blood 0.0.23 during the upstream package install is expected. Rea selects 0.0.26 for its builds. [Inspect upstream changes](docs/commands.md#how-a-take-works) before [changing the pin](docs/engine.md#update-deliberately).

**General imports** need a decodable local video with strictly increasing presentation times. The canvas limit is 7,680 pixels on either axis and 35,389,440 pixels in total. See [input limits](docs/commands.md#input-limits) for high bit depth, odd sizes, transparency, variable timing and tiled rendering.

**Cels** accepts 8-bit SDR H.264 or AV1 4:2:0 in MP4, M4V or MOV. Use square pixels, even dimensions of at least 16, a zero start and 2–65,536 pictures at a constant whole-number rate of 1–240 fps. Fine type, noise and gradients may change. [Check limits and storage](docs/cels.md#limits-and-verification) before a long job.

### Configuration

No variables are required for the normal install. [The launcher](scripts/environment) reads the shell environment directly. Leave overrides unset on a fresh machine. Keep access tokens and private media out of the checkout.

| Optional setting | Default | Use |
| --- | --- | --- |
| `BLOODSHOT_ROOT` | Managed checkout in `target/` | Use a local Git checkout at the exact upstream pin. |
| `BLOOD_BIN`, `BLOOD_STD_STORE` | `target/toolchains/` | Supply the matching compiler and standard store. Both digests are checked. |
| `REA_NATIVE` | `target/native/` | Reuse a staged dependency tree and skip native setup. |
| `REA_WGPU_ARCHIVE`, `REA_FFMPEG_ARCHIVE` | Download during setup | Use local copies of the verified release archives. |
| `BLOOD_CACHE_DIR` | `$XDG_CACHE_HOME/rea-bloodshot` or `~/.cache/rea-bloodshot` | Choose an absolute compiler cache outside the checkout. |
| `LP_NUM_THREADS` | 4 | Limit software-rendering workers. |
| `REA_ASR_BACKEND` | `auto` | Choose `native` or `faster-whisper` for [optional speech analysis](docs/production.md#separate-measurements-from-editorial-judgment). |

## Reproduce the checks

```sh
./tests/quickstart
./rea check
./rea lint
./rea test
./rea test --release
```

These commands check the README recipe, compilation, lint and both test profiles. To work on the export checks alone, run the following after setup.

```sh
./rea test -k delivery
./tests/delivery
```

The first command selects two meter tests. The second uses generated media to check AAC padding, late and shortened soundtracks, malformed meter output and small-patch warnings.

```sh
./tests/release
./tests/engine
```

The full local suite needs `jq` and [uv](https://docs.astral.sh/uv/). It checks [links and shell syntax](tests/guide.py), [native help](tests/help), offline rendering, editing and recovery. The separate engine suite checks upstream Bloodshot. Review [test dependencies and exceptions](docs/commands.md#reproduce-the-checks) and [measured outcomes](docs/verification.md). First runs can download additional packages.

## Production handoff

Rea runs locally. There is no hosted service to deploy. Keep a known-good checkout and its assets until the next build passes. For repeatable renders, build a [private film executable](docs/commands.md#make-an-original-film) and retain its fonts, source, tool versions and logs together.

```sh
./rea stack > target/stack.txt
git rev-parse HEAD > target/revision.txt
./rea audit target/proof/drawing.mp4 --delivery > target/checked.json
jq -e '.passed and .delivery.picture_clean' target/checked.json
sha256sum target/proof/drawing.mp4 > target/drawing.sha256
sha256sum --check target/drawing.sha256
```

This records the stack and checkout, checks the compressed demo and verifies its file hash. For a finished movie, check the actual file you will transfer. Add `--sound` for a timed soundtrack and `--loop` for a repeating cut. [Delivery checks](docs/commands.md#check-a-final-export) include all picture warnings, both audio endpoints and an independent measurement of the decoded peak. Watch the transitions and listen to the final mix. Publication requires separate approval.

| Example | What to try |
| --- | --- |
| [Fold](examples/fold/) · [Layers](examples/layers/) · [Sticker](examples/sticker/) | Rotate a mesh, recolor an occluded disc or edit a soft shadow. |
| [How does an LLM work?](films/llm/) | Rebuild an original Bloop lesson with sound, captions and three platform endings. |
| [Friendship Day](films/friendship/) | Compare two directed versions with seven independently timed rigs. |
| [Two renders](films/two-renders/) | [Rehearse](films/two-renders/#try-the-whole-workflow-without-private-artwork), [screen your own clip](films/two-renders/#screen-your-own-clip) or [scrub both drawings](films/two-renders/#compare-every-frame). The [production plan](films/two-renders/production.md) covers the Rex pullback and [release](films/two-renders/#watch-a-verified-copy). |
| [The Jump Test](films/head-to-head/#reproduce) | Render the benchmark edit, inspect every panel and [verify a copy](films/head-to-head/release.md#verify-a-download). |

## Troubleshooting

| Symptom | Next check |
| --- | --- |
| `Missing cc` or `Cannot compile and link C++` | Install the [host packages](#1-prepare-an-ubuntu-host). Check the Ubuntu Universe indexes if the doctor cannot find Clang or fonts. |
| `Bloodshot revision must be…` or a checksum fails | Check overrides in [Configuration](#configuration). Retry setup in a fresh shell or clean checkout. Preserve the failing log and the original checksums. |
| `existing files are protected` | Pick a new file or directory. Keep the previous take until the replacement verifies. |
| A recovered master looks right but fails verification | Compare the first mismatching frame, native sample format and timestamps with [diagnose](docs/production.md#diagnose-a-difference). |
| `variable exposure at frame…` | Audit a constant-rate viewing copy. Verify the original variable timing against the master separately. |
| `passed` is false on an export | Read the [flagged ranges and meter results](docs/commands.md#check-a-final-export), check the encoded sound and review the affected frames. |

## Contributing

Read [AGENTS.md](AGENTS.md) and the [production guide](docs/production.md). Include the smallest reproducible fixture for a bug, the commands you ran and the result. Use synthetic inputs in public reports. Review changes to both the drawing and the recovered master. A corrected master can hide a regression in the drawing.

## License and assets

Rea Bloodshot’s source code and documentation are available under the [MIT License](LICENSE).

The included Bloop films, recordings and artwork fall outside this license. [Inter Tight](films/llm/source/fonts/Inter-Tight-OFL.txt), [Nunito](films/llm/source/fonts/Nunito-OFL.txt) and third-party dependencies retain their own licenses. Obtain permission for any source material you plan to share.
