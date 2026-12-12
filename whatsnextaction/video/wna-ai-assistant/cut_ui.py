#!/usr/bin/env python3
"""Cuts the AI assistant recordings (sob 12. 12., iPhone, native app, light theme) into the UI track assets/ui.mp4 (video 0-14.7 s).

Recordings in ../raw (1180x2556, 60 fps), times from frame differences (dark first take kept as *-dark.mp4):
  ai-01-assistant  sentence in the field 0-0.85, Send 0.9, bubble + "Thinking" 0.9-14.3,
                   "Created ..." and CHANGES 14.5-18.3, still 18.4-19.9
  ai-02-lists      reply + Changes 0-2.4, panel closed 2.5 (Engage), Projects 3.9-6.7,
                   project "Plan New Year's Eve with the Hendersons" with its next action 6.9-10.2
ai-01 -> ai-02 is a 0.3 s cross-fade at 11.2 (j4); inside a recording hard cuts on still screens and speed changes.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
XF = 0.3
C1, C2 = "ai-01-assistant.mp4", "ai-02-lists.mp4"

# (file, src_in, src_out, video_in, video_out)
GROUPS = [
    [(C1, 0.0, 0.85, 0.0, 3.9),     # sentence in the field, still (j1)
     (C1, 0.85, 4.0, 3.9, 6.9),     # Send, bubble, Thinking (j2)
     (C1, 14.3, 19.9, 6.9, 11.5)],  # Created ..., CHANGES (j3)
    [(C2, 4.0, 6.7, 11.2, 12.8),    # Projects with the new project (j4)
     (C2, 6.95, 9.6, 12.8, 14.7)],  # project with its next action
]


def cut(out):
    files = [C1, C2]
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
        off = GROUPS[gi][0][3]
        fc.append(f"[{prev}][g{gi}]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{gi}]")
        prev = f"x{gi}"
    fc.append(f"[{prev}]format=yuv420p[out]")
    args += ["-filter_complex", ";".join(fc), "-map", "[out]", "-an", "-c:v", "libx264", "-crf", "17", out]
    subprocess.run(args, check=True)
    print("wrote", out)


if __name__ == "__main__":
    ui = os.path.join(HERE, "assets", "ui.mp4")
    cut(ui)
    li = os.path.join(HERE, "..", "wna-ai-assistant-1x1", "assets", "ui.mp4")
    subprocess.run(["cp", ui, li], check=True)
    print("copied", li)
