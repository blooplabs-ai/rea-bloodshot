"""Exercise the download check with synthetic MP4s. No original footage required."""
from pathlib import Path
import runpy
import subprocess
import tempfile

import numpy as np

CHECK = runpy.run_path(str(Path(__file__).with_name("verify_cut.py")))


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", *args], check=True)


def test_clock():
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "original.mp4"
        ffmpeg("-f", "lavfi", "-i", "testsrc2=size=160x90:rate=30", "-frames:v", "12",
               "-c:v", "libx264", "-bf", "0", "-video_track_timescale", "60000", source)
        read = CHECK["read_cut"]
        original = read(source, 12, 30)
        # The 60 fps edits can have B-frames and use a different time base.
        edit = Path(folder) / "edit.mp4"
        ffmpeg("-f", "lavfi", "-i", "testsrc2=size=160x90:rate=60", "-frames:v", "24",
               "-c:v", "libx264", "-bf", "3", "-video_track_timescale", "48000", edit)
        read(edit, 24, 60)

        # Stream copy preserves every picture. Delaying just frame 4 also preserves
        # the average frame rate and the total duration.
        for name, timing in (("slow", "ts=2*TS:duration=2*DURATION"),
                             ("offset", "ts=TS+60000"),
                             ("late", r"ts=TS+500*eq(N\,4)")):
            path = Path(folder) / f"{name}.mp4"
            ffmpeg("-i", source, "-c", "copy", "-bsf:v", "setts=" + timing, path)
            np.testing.assert_array_equal(CHECK["A"]["luma"](path, count=12), original)
            try:
                read(path, 12, 30)
            except ValueError as error:
                if "timing" not in str(error):
                    raise
            else:
                raise AssertionError(f"accepted {name} cut")


if __name__ == "__main__":
    test_clock()
    print("PASS  Accepted 30 and 60 fps, rejected half speed, a shifted start and one late frame")
