#!/usr/bin/env python3
"""Record an autoplaying Rive CLI project locally. Requires Python 3.9+ and FFmpeg."""

import argparse
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("output", type=Path, help="New MP4 outside the project directory")
    parser.add_argument("--seconds", required=True, type=float)
    parser.add_argument("--fps", type=int, choices=(30, 60), default=60)
    parser.add_argument("--viewport", help="Capture size, e.g. 800x800. Defaults to the artboard size.")
    parser.add_argument("--fit", choices=("contain", "layout"), default="contain",
                        help="Fit a fixed design or let a responsive scene lay itself out.")
    parser.add_argument("--audio", type=Path, help="Optional synchronized audio track starting at zero")
    args = parser.parse_args()
    project, output = args.project.resolve(), args.output.resolve()
    if not (project / "rive.yaml").is_file():
        parser.error("Choose a Rive project directory containing rive.yaml.")
    if output.suffix.lower() != ".mp4" or output.exists() or project in output.parents:
        parser.error("Use a new .mp4 path outside the project, e.g. ../take-02.mp4.")
    if not math.isfinite(args.seconds) or args.seconds <= 0 or args.seconds * args.fps < 2:
        parser.error("Use a duration of at least two frames.")
    if args.viewport and not re.fullmatch("[1-9][0-9]*x[1-9][0-9]*", args.viewport):
        parser.error("Use a viewport like 800x800.")
    if args.audio and not args.audio.is_file():
        parser.error("The audio file does not exist.")
    for tool in ("rive", "ffmpeg"):
        if not shutil.which(tool):
            parser.error(f"Install {tool} and check PATH.")
    subprocess.run(["rive", str(project), "--verify"], check=True)
    count = round(args.seconds * args.fps)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as folder:
        work = Path(folder)
        # Step the 60 Hz simulation without duplicating the endpoint of a loop.
        with (work / "frames.txt").open("w") as stream:
            for i in range(count):
                if i:
                    print("advance", 60 // args.fps, file=stream)
                print(f"screenshot f{i:06}.png", file=stream)
            print("quit", file=stream)
        command = ["rive", str(project), "--quiet", "--commands=frames.txt", f"--fit={args.fit}"]
        if args.viewport:
            command.append(f"--viewport={args.viewport}")
        result = subprocess.run(command, cwd=work, stdout=subprocess.PIPE, text=True)
        for line in result.stdout.splitlines():
            if line.startswith("err "):
                raise SystemExit(line)
        result.check_returncode()
        frames = sorted(work.glob("f*.png"))
        if len(frames) != count:
            raise SystemExit(f"Rive captured {len(frames)} of {count} frames.")
        first = frames[0].read_bytes()
        if all(frame.read_bytes() == first for frame in frames[1:]):
            raise SystemExit("All frames match. Check autoplay, timeline, interaction and capture duration.")
        encode = ["ffmpeg", "-v", "error", "-n", "-framerate", str(args.fps), "-i", "f%06d.png"]
        if args.audio:
            encode += ["-i", str(args.audio.resolve()), "-map", "0:v", "-map", "1:a:0",
                       "-af", "apad", "-shortest", "-c:a", "aac", "-b:a", "160k"]
        encode += ["-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-c:v", "libx264", "-crf", "15",
                   "-pix_fmt", "yuv420p", "-movflags", "+faststart", "take.mp4"]
        subprocess.run(encode, cwd=work, check=True)
        with (work / "take.mp4").open("rb") as src, output.open("xb") as dst:
            shutil.copyfileobj(src, dst)
    print(f"{output} ({count} frames, {args.fps} fps)")


if __name__ == "__main__":
    main()
