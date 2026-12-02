#!/usr/bin/env python3
"""Cuts the Weekly Review recordings (pet 20. 11., PWA on iPhone) into the UI track assets/ui.mp4 (video 0-10.9 s).

Recordings (1180x2556, 60 fps), times from frame differences:
  wr-01-start     Engage 0-2.5, menu 2.5-5.8, Weekly Review idle (6 steps, Start Review) 5.85-12.5, tap Start 12.5,
                  0 of 6 from 12.65 to 15.77
  wr-02-steps     0 of 6 to 2.05; ticks at 2.05, 4.2, 6.3, 8.65, 10.85, 13.45 (6 of 6, Complete enabled); end 15.55
  wr-03-complete  6 of 6 0-3.45, tap Complete 3.45, celebration 3.55, "Review complete / Your system is current." to 6.17
Groups are joined with a 0.3 s cross-fade at 5.95 / 8.2; inside a group only straight speed changes (calm style).
Start tap lands on j2 (3.55), Complete tap at ~8.6 just after j4 (8.35).
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
UI_IN, XF = 0.0, 0.3
C1, C2, C3 = "wr-01-start.MP4", "wr-02-steps.MP4", "wr-03-complete.MP4"

# (file, src_in, src_out, video_in, video_out)
GROUPS = [
    [(C1, 8.95, 12.5, 0.0, 3.55),    # Weekly Review idle, 6 steps ("Friday, 5 pm ..."); tap Start on j2
     (C1, 12.5, 15.4, 3.55, 6.25)],  # 0 of 6 ("Fifteen minutes. Six lists.")
    [(C2, 1.8, 13.6, 5.95, 7.7),     # six ticks ("One look at everything.")
     (C2, 13.6, 15.5, 7.7, 8.5)],    # 6 of 6, still
    [(C3, 3.0, 6.15, 8.2, 10.9)],    # tap Complete, celebration ("Nothing hidden. Nothing forgotten.")
]

def cut(out):
    files = sorted({s[0] for g in GROUPS for s in g})
    args = ["ffmpeg", "-v", "error", "-y"]
    for f in files:
        args += ["-i", os.path.join(RAW, f)]
    fc, k = [], 0
    for gi, g in enumerate(GROUPS):
        for (f, a, b, va, vb) in g:
            speed = (b - a) / (vb - va)
            fc.append(f"[{files.index(f)}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{speed:.5f},fps=30,scale=720:-2,setsar=1,settb=1/30[s{k}]")
            k += 1
        first = k - len(g)
        fc.append("".join(f"[s{i}]" for i in range(first, k)) + f"concat=n={len(g)}:v=1:a=0[g{gi}]")
    prev = "g0"
    for gi in range(1, len(GROUPS)):
        off = GROUPS[gi][0][3] - UI_IN
        fc.append(f"[{prev}][g{gi}]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{gi}]")
        prev = f"x{gi}"
    fc.append(f"[{prev}]format=yuv420p[out]")
    args += ["-filter_complex", ";".join(fc), "-map", "[out]", "-an", "-c:v", "libx264", "-crf", "17", out]
    subprocess.run(args, check=True)
    print("wrote", out)


if __name__ == "__main__":
    cut(os.path.join(HERE, "assets", "ui.mp4"))
