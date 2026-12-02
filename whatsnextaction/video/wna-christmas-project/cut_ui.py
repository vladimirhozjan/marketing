#!/usr/bin/env python3
"""Cuts the Christmas recordings (pet 27. 11., desktop web 2880x1800) into the UI track assets/ui.mp4 (video 0-14.15 s).

Recordings in ../raw, times from frame differences:
  xp-01-project  Projects list 0-2.0 (Christmas "No next action"), click 2.0, project page 2.95-4.6
                 ("What's the next physical step?"), click Brainstorm ~4.6, empty map 5.0-
  xp-02-map      empty map to 6.2; 16 ideas added live over MCP at 6.2 ... 40.5 (every ~2.2 s); Fit 58.0; mouse 58.6-69
  xp-03-turn     full map 0-4.8, Turn into actions 4.85, dialog 4.9-12.2 (scroll 6.8-9.8), Add 12 actions 12.2,
                 map with ticks + toast 12.5-15.5, < Project 15.8, project page 16.0, scrolled backlog 18.4-19.6
Crop: per shot, tight around the content (no sidebar), always at the frame aspect 1280:976, so text stays readable
on a phone; the wide map keeps all 16 ideas. Calm style: hard cuts only on still screens, straight speed changes.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
C1, C2, C3 = "xp-01-project.mov", "xp-02-map.mov", "xp-03-turn.mov"
# per-shot crops (w, x, y) in the 2880x1800 recording, all at the frame aspect 1280:976
LIST = (1400, 540, 120)   # Projects list / project page: text at the left of the content area
PAGE = (1400, 540, 330)   # project page down to the yellow "What's the next physical step?"
FILL = (2240, 520, 100)   # map before Fit sits further left
MAP = (2160, 620, 150)    # whole map plus the top bar with Turn into actions
DIALOG = (1760, 570, 200) # Turn ideas into actions dialog
BACKLOG = (1500, 540, 320) # scrolled backlog with the 12 actions
OUT_W = 1280  # height follows the crop aspect (976)

# (file, src_in, src_out, video_in, video_out, crop)
SEGS = [
    (C1, 0.5, 2.55, 0.0, 2.05, LIST),     # Projects list, Christmas "No next action", click (j1 hook)
    (C1, 2.95, 4.6, 2.05, 3.7, PAGE),     # project page, "What's the next physical step?", click Brainstorm (j2 3.35)
    (C2, 5.6, 41.2, 3.7, 9.4, FILL),      # map fills in live, 16 ideas (~6.2x) (j2 "one map", j3 "no order")
    (C3, 3.3, 4.95, 9.4, 10.9, MAP),     # full map, click Turn into actions (j4 10.65)
    (C3, 4.95, 5.55, 10.9, 11.5, DIALOG),   # dialog, 12 ticked ideas
    (C3, 11.55, 12.45, 11.5, 12.2, DIALOG), # dialog, click Add 12 actions ("One click")
    (C3, 12.5, 13.9, 12.2, 12.9, MAP),   # map with ticks, toast "12 actions added"
    (C3, 18.4, 19.65, 12.9, 14.15, BACKLOG), # project backlog with the 12 actions ("Ideas become steps")
]


def cut(out):
    files = [C1, C2, C3]
    args = ["ffmpeg", "-v", "error", "-y"]
    for f in files:
        args += ["-i", os.path.join(RAW, f)]
    fc = []
    for k, (f, a, b, va, vb, (cw, cx, cy)) in enumerate(SEGS):
        ch = round(cw * 976 / 1280 / 2) * 2
        speed = (b - a) / (vb - va)
        fc.append(f"[{files.index(f)}:v]fps=60,trim={a}:{b},setpts=(PTS-STARTPTS)/{speed:.5f},fps=30,crop={cw}:{ch}:{cx}:{cy},"
                  f"scale={OUT_W}:-2:flags=lanczos,setsar=1,settb=1/30[s{k}]")
    fc.append("".join(f"[s{k}]" for k in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0,format=yuv420p[out]")
    args += ["-filter_complex", ";".join(fc), "-map", "[out]", "-an", "-c:v", "libx264", "-crf", "17", out]
    subprocess.run(args, check=True)
    print("wrote", out)


if __name__ == "__main__":
    ui = os.path.join(HERE, "assets", "ui.mp4")
    cut(ui)
    li = os.path.join(HERE, "..", "wna-christmas-project-1x1", "assets", "ui.mp4")
    subprocess.run(["cp", ui, li], check=True)
    print("copied", li)
