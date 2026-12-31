"""Check the published panels and inject known faults without the original video."""
import argparse
import json
from fractions import Fraction
from functools import partial
from pathlib import Path
import runpy
import subprocess
import tempfile
from zipfile import ZipFile

import numpy as np

HERE = Path(__file__).resolve().parent
A = runpy.run_path(str(HERE / "alignment.py"))


def originals(archive):
    """Open only the two known entries. Verify sizes and digests before decoding."""
    report = json.loads((HERE.parent / "evidence/comparison.json").read_bytes())
    with tempfile.TemporaryDirectory() as folder, ZipFile(archive) as z:
        for tool in ("video", "cels"):
            name = tool + ".mp4"
            if z.namelist().count(name) != 1 or z.getinfo(name).file_size != report["runs"][tool]["bytes"]:
                raise ValueError(f"unexpected {name}")
            (Path(folder) / name).write_bytes(z.read(name))
        return {k: A["reference"](Path(folder), report, k, {}) for k in ("video", "cels")}


def challenge(label, frame_range, movie, compare, swapped, stride):
    """Each moving view must reject two early, two late, a freeze and a swap."""
    first, end = frame_range
    for delta in (-2, -1, 1, 2):
        indices = np.arange(len(movie))
        changed = indices[first:end] + delta * stride
        indices[first:end] = np.clip(changed, first, end - 1)
        result = compare(movie[indices])
        if A["aligned"](result) or result["preferred_offset"] != delta:
            raise ValueError(f"{label} missed a shift of {delta} source frames")
    frozen = np.arange(len(movie))
    frozen[first:end] = first
    if A["aligned"](compare(movie[frozen])) or A["aligned"](swapped):
        raise ValueError(f"{label} missed a freeze or a swapped input")
    return 6


def read_cut(path, count, fps, **layout):
    """Check the presentation clock before raw luma decoding discards timestamps."""
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-select_streams", "v:0",
        "-show_entries", "stream=time_base,duration_ts:packet=pts,duration", "-of", "json", path,
    ]))
    packets = probe.get("packets", [])
    if len(packets) != count:
        raise ValueError(f"{path.name}: expected {count} video packets, got {len(packets)}")
    stream = probe["streams"][0]
    step = 1 / (fps * Fraction(stream["time_base"]))
    if stream.get("duration_ts") != count * step:
        raise ValueError(f"{path.name}: wrong video timing for {count} frames at {fps} fps")
    # H.264 packets can arrive in decode order. Compare in presentation order.
    for i, packet in enumerate(sorted(packets, key=lambda p: p.get("pts", -1))):
        if packet.get("pts") != i * step or packet.get("duration") != step:
            raise ValueError(f"{path.name}: wrong video timing at frame {i} ({fps} fps)")
    return A["luma"](path, count=count, **layout)


def verify(folder):
    refs = originals(folder / "First-Renders.zip")
    screen = read_cut(folder / "Uncut-Comparison-4K.mp4", A["COUNT"], 30, screen=True)
    accepted = rejected = 0
    left, right = np.split(screen, 2, axis=2)
    for tool, section, other in (("video", left, right), ("cels", right, left)):
        compare = partial(A["score"], expected=refs[tool])
        if not A["aligned"](compare(section)):
            raise ValueError(f"uncut {tool} panel mismatch")
        accepted += 1
        rejected += challenge(tool, (0, len(section)), section, compare, compare(other), stride=1)
    del left, right, screen
    print("PASS  Uncut comparison, both sides, all 766 frames")
    for suffix in ("Vertical", "4K", "1080p"):
        path = folder / f"The-Jump-Test-{suffix}.mp4"
        if not path.exists():
            continue
        phone = suffix == "Vertical"
        movie = read_cut(path, 720 if phone else 1860, 60, portrait=phone)
        for scene, (start, end, _, _) in A["PHONE" if phone else "SCENES"].items():
            for tool, ref in refs.items():
                compare = partial(A["feature_panel"], ref=ref, scene=scene, tool=tool)
                result = compare(movie)
                label = f"{suffix} {scene} {tool}"
                if not A["aligned"](result):
                    raise ValueError(f"{label} panel mismatch")
                accepted += 1
                if result["motion_required"]:
                    swapped = compare(movie, ref=refs["video" if tool == "cels" else "cels"])
                    rejected += challenge(label, (start, end), movie, compare, swapped, stride=2)
        del movie
        print(f"PASS  {suffix} edit, both drawings in every comparison")
    print(f"PASS  {accepted} views matched and {rejected} injected faults were rejected")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", type=Path, help="First-Renders.zip, uncut MP4 and any downloaded edits")
    verify(cli.parse_args().folder)
