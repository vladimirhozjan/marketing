#!/usr/bin/env python3
"""Cuts the year review recordings (pet 18. 12., iPhone 17 Marketing simulator, demo account, light theme)
into the UI track assets/ui.mp4 (video 0-14.7 s, H13 fades in over it from 14.3).

Recordings in ../raw (1206x2622), made by a scratch UI test (taps and typing). simctl records a variable frame
rate (a frame only when the screen changes), so both are first made constant 30 fps (*-cfr.mp4, see cfr below).
Times are in those:
  yr-raw-cfr     Horizons top 0-5.8 and 10-13.2, scroll + Add a goal 13.2-15, goal typed 20-32.5 (added 33),
                 Add project -> New project 35-37, name + outcome typed 40-61, Area Family 64-67,
                 Create Project -> Horizons, Family and goal "1 project" 71-78
  yr-raw-2-cfr   project opens 29, step typed 35-49.5, step added 50 (English keyboard)
yr-raw-2 has a 12 h clock (11:37); its clock corner is covered with the 23:36 corner of yr-raw.
yr-raw -> yr-raw-2 is a 0.3 s cross-fade at 10.6 (j4); inside a recording hard cuts, speed at most 2x (calm UI rule).
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
XF = 0.3
C1, C2 = "yr-raw-cfr.mp4", "yr-raw-2-cfr.mp4"
CLOCK = (0, 0, 400, 165)  # x, y, w, h of the status bar clock corner
CLOCK_FROM = 75.0         # yr-raw-cfr time with "23:36"

# (file, src_in, src_out, video_in, video_out)
GROUPS = [
    [(C1, 0.2, 5.8, 0.0, 5.6),      # Horizons, Areas of focus: Work 1, Family none (j1, j2)
     (C1, 10.1, 10.9, 5.6, 6.4),    # same screen
     (C1, 13.2, 15.2, 6.4, 7.4),    # scroll to Goals, Add a goal (j3)
     (C1, 31.2, 33.0, 7.4, 8.3),    # goal typed and added
     (C1, 35.2, 36.8, 8.3, 9.1),    # Add project -> New project
     (C1, 66.6, 68.2, 9.1, 9.9),    # name, outcome, Area Family
     (C1, 69.8, 71.8, 9.9, 10.9)],  # Create Project -> Family and goal "1 project"
    [(C2, 28.6, 30.6, 10.6, 11.6),  # project opens (j4)
     (C2, 47.2, 50.0, 11.6, 13.0),  # first step typed and added
     (C2, 50.0, 51.7, 13.0, 14.7)],  # still, to H_IN + 0.3
]


def cfr():
    """yr-raw.mp4 -> yr-raw-cfr.mp4 (constant 30 fps), once."""
    for f in (C1, C2):
        out = os.path.join(RAW, f)
        if not os.path.exists(out):
            src = out.replace("-cfr.mp4", ".mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "fps=30", "-c:v", "libx264",
                            "-crf", "14", "-preset", "fast", out], check=True)


def cut(out):
    files = [C1, C2]
    x, y, w, h = CLOCK
    args = ["ffmpeg", "-v", "error", "-y"]
    for f in files:
        args += ["-i", os.path.join(RAW, f)]
    args += ["-ss", str(CLOCK_FROM), "-i", os.path.join(RAW, C1)]
    fc = [f"[2:v]trim=end_frame=1,crop={w}:{h}:{x}:{y},scale=iw*720/1206:-2,setsar=1[clk]"]
    k = 0
    for gi, g in enumerate(GROUPS):
        for (f, a, b, va, vb) in g:
            speed = (b - a) / (vb - va)
            fc.append(f"[{files.index(f)}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{speed:.5f},fps=30,scale=720:-2,setsar=1,settb=1/30[s{k}]")
            k += 1
        first = k - len(g)
        fc.append("".join(f"[s{i}]" for i in range(first, k)) + f"concat=n={len(g)}:v=1:a=0[g{gi}]")
    fc.append(f"[g1][clk]overlay=x={x * 720 // 1206}:y={y * 720 // 1206}:eof_action=repeat[g1c]")
    fc.append(f"[g0][g1c]xfade=transition=fade:duration={XF}:offset={GROUPS[1][0][3]:.3f},format=yuv420p[out]")
    args += ["-filter_complex", ";".join(fc), "-map", "[out]", "-an", "-c:v", "libx264", "-crf", "17", out]
    subprocess.run(args, check=True)
    print("wrote", out)


if __name__ == "__main__":
    cfr()
    ui = os.path.join(HERE, "assets", "ui.mp4")
    cut(ui)
    li = os.path.join(HERE, "..", "wna-year-review-1x1", "assets", "ui.mp4")
    subprocess.run(["cp", ui, li], check=True)
    print("copied", li)
