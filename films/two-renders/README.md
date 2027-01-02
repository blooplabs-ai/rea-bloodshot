# Two renders

**Can two local drawing tools recover the same motion?** A camera pulls back from a filename into two Rex sessions. Each tool draws the same clip. Compare the results at full speed, inspect the largest miss and see the measured export times.

[Render the opening](#render-the-opening) · [Screen your own clip](#screen-your-own-clip) · [Measured results](results.md) · [Director’s copy](notes/README.md) · [Production plan](production.md) · [Frame viewer](#compare-every-frame) · [Set up both tools](checks/README.md) · [3D source](seed/main.blood) · [Edit](source/edit.blood) · [Stereo effects](source/sound.blood) · [How recovery differs](../../README.md#what-exact-means)

Use the default branch to run a new comparison. The [production snapshot](https://github.com/blooplabs-ai/rea-bloodshot/tree/543ea5242dffb3199ea2486a68eca87fed5fcc77) preserves the code and renderer used for the timed runs. The [results](results.md#run-conditions) identify the exact commit for each input. Run times depend on the host.

## Render the opening

The [14-second opening](source/titles.blood) pulls back from `clip.mp4` to two Rex sessions. Four dials show the [order of the trials](checks/README.md#run), then three filmstrips line up on frame 024. The commands are abbreviated. The dials illustrate run order only. This standalone cut reads no movie or timing data and reports no winner.

After [installing Rea for Bloodshot](../../README.md#first-render), run from the repository root with `fonts-dejavu-core` and `fonts-noto-mono` installed. This cut needs no Rea Video checkout. Choose a fresh directory for each render.

```sh
mkdir -p target
films/two-renders/render titles target/opening-hd
(cd target/opening-hd && sha256sum --check --strict SHA256SUMS)
films/two-renders/render titles target/opening-4k --4k
(cd target/opening-4k && sha256sum --check --strict SHA256SUMS)
```

Play `Two-Renders-Opening-HD.mp4` or `Two-Renders-Opening-4K.mp4` in the respective directory. Each contains 840 frames at 60 fps with [stereo effects](source/sound.blood). The same code schedules each dial and its two clicks. The strips make contact sounds as the numbers change. The mix is also saved as a 24-bit, 48 kHz `foley.wav`.

The command checks the scene, mix and four reverse seeks before encoding. It then decodes both streams, verifies their durations, runs the strict picture and sound audit, and checks the output hashes. Any picture warning stops the opening before it gets a delivery manifest. Use [Screen your own clip](#screen-your-own-clip) for a film with measured times and playback.

## Watch a verified copy

If you have the private evidence ZIP, you can check the film with coreutils and unzip before installing either renderer. From the repository root, set `downloads` to the directory that contains the ZIP. Use the HD release for this example.

```sh
set -e
downloads="$HOME/Downloads"
edition=HD
name="Two-Renders-$edition"
grep -F "  $name-Evidence.zip" films/two-renders/notes/SHA256SUMS |
    (cd "$downloads" && sha256sum --check --strict -)
mkdir -p target
review=$(mktemp -d "$PWD/target/review.XXXXXXXX")
unzip -q "$downloads/$name-Evidence.zip" -d "$review"
(cd "$review/$name" && sha256sum --check --strict SHA256SUMS)
printf 'Verified folder %s\n' "$review/$name"
```

Play `master/Two-Renders.mp4` and open `review.html` offline. The `pair` folder holds all three full-size recordings, the unrounded measurements and the process receipts. Keep the files private.

After [setting up both tools](checks/README.md#prepare-the-reference), use the same shell and [CPU selection](checks/README.md#check-the-host) to verify the extracted edit and time a fresh run. This reuses only the flattened movie. It needs no sculpture. Preserve the archive. Choose a new output path for each retest.

```sh
checked="$review/$name"
films/two-renders/render pixels "$checked/pair"
films/two-renders/render delivery "$checked/pair" "$checked/master"
./tests/paired-run "$checked/pair/source.mp4" "target/retest-$edition" all
films/two-renders/render pixels "target/retest-$edition/pair"
```

## Start with the evidence

The input to each program is the same silent, flattened MP4. Side A is [Rea Video](https://github.com/JuneYaooo/rea-video/tree/fc2879f92e7392311aa312bbba2fe5c1a7c30362). Side B is [Rea for Bloodshot](https://github.com/blooplabs-ai/rea-bloodshot). Compare each tool’s first export, including visible failures. During import Rea for Bloodshot tests motion fits against source pixels. The export excludes the saved pixel corrections used for lossless recovery. The edit uses short, typeset replays of the Rex commands. The elapsed times come from the recorded CLI runs.

Use the [root setup](../../README.md#first-render) and [reference setup](checks/README.md#prepare-the-reference) first. On Ubuntu, the comparison film also uses the `fonts-dejavu-core` and `fonts-noto-mono` packages and the licensed [body face](../llm/source/fonts/Body600.ttf). Run the commands below from the repository root. Use a clean checkout, a new directory per run and an available set of CPUs. Keep the checkouts fixed until scoring finishes.

[Choose a free CPU list](checks/README.md#check-the-host) first. The examples use CPUs 2 through 5 when `REA_PAIR_CPUS` is unset. Run `films/two-renders/render doctor` before a long render. It checks both clean checkouts, the reference installation and models, the selected CPUs, offline isolation, film fonts and the native Bloodshot renderer. It also checks the sculpture if `REA_SEED_MODEL` is set. [Resolve setup failures](checks/README.md#check-the-host) before choosing a source.

### Try the whole workflow without private artwork

The procedural rehearsal makes a small, silent test input at 960 × 540 with six samples per pixel. It runs one pass per tool, checks both movies and renders a labeled 720p edit. Expect a noticeable CPU render time even for the rehearsal. All generated files live under `target/`.

```sh
export REA_PAIR_CPUS="${REA_PAIR_CPUS:-2-5}"
films/two-renders/render doctor
films/two-renders/render study target/sprout
./tests/paired-run target/sprout/Sprout.mp4 target/practice rehearsal
pair=target/practice/pair
films/two-renders/render review "$pair" target/practice.html
films/two-renders/render rehearsal "$pair" target/rehearsal
(cd target/rehearsal && sha256sum -c SHA256SUMS)
films/two-renders/render delivery "$pair" target/rehearsal
```

The on-screen name `source.mp4` is the movie supplied in `pair/`. The timings in this rehearsal are for testing the edit only.

## Screen your own clip

The [two-session benchmark](checks/README.md#run) records the first drawing from each program. Give `screen` the same local MP4 and its measured pair. It checks the source byte for byte before compiling the edit. A stale pair, a different source or an unverified set of timings stops the render. The movie uses `clip.mp4` on screen so the original path stays private.

Use an unrotated, square-pixel H.264 track in YUV420P with even dimensions and evenly spaced exposures starting at zero. The screening edit takes 2 or more frames, up to 60 seconds and up to 60 fps. Keep each source in its own working folder. Use fresh output paths.

If your local MP4 or MOV has sound, [extract the picture track](checks/silent) once. This leaves the uploaded file untouched and checks each compressed packet and its presentation and decode timestamps. Keep the original digest and packet record private. All benchmark timings exclude this step.

```sh
mkdir -p target
films/two-renders/render silent "my clip.mov" target/input
(cd target/input && sha256sum -c --strict SHA256SUMS)
movie=target/input/silent.mp4
```

With [both checkouts ready](checks/README.md#check-the-host), run the commands below. Set `movie` to a local silent file first, or leave it unset to use the included Transit example.

```sh
movie="${movie:-target/Transit.mp4}"
pair=target/screen-trials/pair
film=films/two-renders/render
"$film" doctor
./tests/paired-run "$movie" target/screen-trials all
"$film" screen "$movie" "$pair" target/screen-stills --check
"$film" screen "$movie" "$pair" target/screen-proof --proof
"$film" delivery "$pair" target/screen-proof
```

`--check` renders the cover, stereo effects and eleven stills, then checks five seeks in reverse. `--proof` renders the full edit at 960 × 540. Both accept a labeled rehearsal. To finish a four-trial run, keep the same `movie`, `pair` and `film` variables and omit the flag.

```sh
"$film" screen "$movie" "$pair" target/screen-master
"$film" delivery "$pair" target/screen-master
(cd target/screen-master && sha256sum --check --strict SHA256SUMS)
```

Open `target/screen-master/Two-Renders.mp4`. The comparison canvas is 1920 × 1080 or 3840 × 2160 for an input at least 3840 pixels wide or 2160 pixels tall. The camera fits each complete picture at its original aspect ratio. The cut holds the most difficult frame for Rea for Bloodshot and moves closer on all three views. All foley comes from [Blood](source/sound.blood).

The [edit clock](source/clock.blood) gives the input, both first exports and the split view the same number of 60 Hz exposures. Each pass rounds up once, by less than a display tick. The rest of the film lasts 22 seconds. For example, 75 frames at 29.97 fps give four 151-tick passes and 1,924 frames in all. The [delivery checker](checks/delivery.py) independently derives the expected picture at each tick. The [Seed production](#production) below keeps its own artwork, camera crop and mechanical sounds.

## Production

### 1. Render or supply the source

The branded scene requires the approved 16-part Bloop GLB from the private artwork library. The [renderer](render) verifies its digest. Pass an absolute path in `REA_SEED_MODEL`. Only the author making the input needs the sculpture.

```sh
export REA_SEED_MODEL=/absolute/path/to/Bloop-Blue.glb
export REA_PAIR_CPUS="${REA_PAIR_CPUS:-2-5}"
films/two-renders/render doctor
films/two-renders/render seed target/seed
(cd target/seed && sha256sum -c SHA256SUMS)
films/two-renders/render input target/seed/Seed-HD.mp4
```

To rehearse with the sculpture, use `films/two-renders/render seed-preview target/small`. Substitute `target/small/Seed-SD.mp4` for the procedural clip above. This 960 × 540 render uses 12 samples per pixel. Reserve it for checking the action and edit. Both production sizes require their own full-resolution trials.

The CPU render uses 96 samples per pixel, three bounces and a 90° shutter on the moving mechanism. The source render alone took about 1 hour 41 minutes in HD and 5 hours 54 minutes in 4K on the shared production host. Both times are outside the benchmark. Use `seed-4k` and a separate directory for native 3840 × 2160. The regular input is 1920 × 1080. Both have 96 exposures in four seconds.

The renderer checks the input at full size. A reflection can pass when a picture shrinks inside a panel and still trigger a local flash check in the original. `input` repeats the test without rendering. It checks a single silent H.264 track, limited-range BT.709, all 96 presentation times, flash limits and freezes. Read the [test cases](../../tests/seed) and check `target/seed/audit.json` before using the input. A generated source that fails inspection gets no checksum list.

Compare the movie hash in `target/seed/SHA256SUMS` with the [approved inputs](inputs.sha256). The production edit names the source only if its digest and resolution agree. If the digest is new, review the silent recording. Commit its approved digest under the matching filename in `inputs.sha256` before timing. Keep a single approved digest per filename. Each resolution has its own trial directory and approval. If only a digest changes between resolutions, note the two checkout IDs in your report. Keep alternate subjects in their own [general benchmark](checks/README.md#run) or rehearsal. Adapt the shot descriptions, foley and timing before presenting another subject.

### 2. Measure and check

```sh
set -e
export REA_PAIR_CPUS="${REA_PAIR_CPUS:-2-5}"
films/two-renders/render doctor
grep -F "  Seed-HD.mp4" films/two-renders/inputs.sha256 | (cd target/seed && sha256sum -c -)
./tests/paired-run target/seed/Seed-HD.mp4 target/trials all
pair=target/trials/pair
films/two-renders/render pixels "$pair"
films/two-renders/render review "$pair" target/review.html
films/two-renders/render check "$pair" target/inspection --ending
```

The runner saves the original routing decision, a warm pass for each method and four alternating trials per method. Each timed launch uses a new home. If the first Rea Video pass declines, its time appears separately in the viewer. The assisted timing includes the label change and excludes that initial probe. `check` verifies the ledger, stream clocks and file digests before compiling the film. It writes eleven stills and a separate [cover image](source/cover.blood), checks five reverse seeks and analyzes the stereo mix.

With `--ending`, the check also renders the 120 closing frames as a silent MP4 at the delivery resolution and runs the strict picture audit. Inspect `ending.mp4` and `ending.json`. This caught a slow push that read as a freeze in the compressed HD title. Omit the flag for a faster still-frame check. Always check the full export after rendering.

[Recount every pixel independently](checks/README.md#verify-a-handoff) before finishing. Review the two unscaled exports, the largest-error frame for each side and the visible attribution at the top and bottom of each plate. On the 60 Hz timeline each 24 Hz exposure lasts either two or three output frames. No interpolated pictures enter the comparison.

### Compare every frame

Open the generated HTML file locally in a browser. It includes every frame of the source and both first drawings. Seed has 96 exposures at 24 fps. Drag the chart or press the arrow keys to move one frame at a time. Hold Shift to step about half a second. Choose a pair and move the divider across the image. Each **Worst frame** button opens the corresponding drawing against the original.

The viewer fits each recording to the window. A preview has at most 640 pixels on the long edge. Seed uses 640 × 360. The chart and table report **full-resolution** measurements. Expand the trial details to see command times, revision IDs and recording hashes. Use the three original MP4s for pixel-level inspection. To check what recovery adds, [run a separate control](checks/README.md#run-a-separate-recovery-control). Keep the HTML as private as the source.

#### Compare several recordings

Pass a short display name with `--label` and repeat `--add NAME PAIR` for additional comparisons. The example below assumes you have the HD and 4K pairs in separate directories. Each pair needs its own set of receipts. Use the same frame count and rate for each recording in a shared viewer. You can mix landscape, portrait and square formats. The viewer embeds the names you choose, so leave out project paths and private information.

```sh
films/two-renders/render review target/uhd-trials/pair target/review-both.html \
    --label "Seed 4K" --add "Seed HD" target/trials/pair
```

Switching recordings pauses playback and keeps the frame, view and divider position. The chart keeps a common error scale. The viewer keeps up to 16 nearby image strips active. The file embeds compressed previews for every frame. For long recordings, budget disk space and browser memory for the complete page. The original-scale measurements stay attached to their own recording. The [Transit exercise](checks/README.md#try-both-on-transit) can supply another example.

### 3. Export the film

```sh
films/two-renders/render film "$pair" target/finished
(cd target/finished && sha256sum -c SHA256SUMS)
films/two-renders/render delivery "$pair" target/finished
```

`Two-Renders.mp4` runs 38 seconds at 60 fps in the input resolution. The package includes the exact measurements used by the titles, font hashes, scene lint, `cover.png`, reference frames, uncompressed original effects and an audit of the encoded picture and sound. `SHA256SUMS` appears only after all checks pass. A failed run stays available for diagnosis. Use a new destination to retry.

The [independent delivery check](checks/README.md#check-the-export) reads the finished MP4, its authored stills and the three input recordings. It prints a JSON report. Preserve that report with the export.

`render rehearsal PAIR NEW_DIRECTORY` accepts a separately marked single-trial rehearsal and renders it at 1280 × 720. `film` rejects rehearsal timings. The edit is specific to this 16:9, 24 fps motion study. The general benchmark itself accepts other constant-rate clips.

### 4. Assemble a private review

Keep the checkout, CPU selection and dependencies used for the trials. Use fresh destinations. The full recovery can use substantially more space than the two MP4 files.

```sh
films/two-renders/render control "$pair" target/control
films/two-renders/render pack "$pair" target/finished target/control target/handoff
```

The [recovery check](checks/README.md#run-a-separate-recovery-control) tests the lossless master and editable timeline separately from the timed run. The [packaging step](checks/README.md#assemble-the-review-files) rechecks the original movies, regenerates the frame viewer and verifies the master. It produces a ZIP, a short results page, `review.html` and `delivery.json`. Record the ZIP digest printed after every archived file passes readback. For the procedural rehearsal use its pair and `target/rehearsal` in place of `target/finished`.

## Review before sharing

Keep the source, the three unaltered recordings in `pair/`, the raw process logs and the checked export together. The visual error chart uses one common scale. The inspection shot deliberately shows the worst frame of our own output. The measured time excludes the editorial render. The sound is newly synthesized in Blood and contains no music, voice or audio from the reference. Review private repository names and artwork before any external release.
