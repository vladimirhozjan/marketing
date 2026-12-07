#!/usr/bin/env python3
"""Cuts the Email to Inbox recordings (pet 4. 12., iPhone, native app) into the UI track assets/ui.mp4 (video 0-12.9 s).

Recordings in ../raw (1180x2556, 60 fps), times from frame differences:
  em-01-forward  Mail inbox (Alex Carter) 0-7.0, open Oakwood 7.0, mail + PDF 7.5-11.3, menu 11.5-12.4 (Forward),
                 "Include attachments" 13.8-15.2, compose 16.7-20.15 ("w" typed), suggestions 20.2-21.6 (full WNA
                 address and an unrelated contact: never shown), To: WNA Inbox 21.7, Send ~23.2
  em-02-inbox    WNA Inbox (item already there, third) 0.7-9.05, open 9.1, detail + scroll to attachment 9.1-13.9,
                 PDF preview 15.0-15.9 (AutoFill banner from 16.0)
  em-03-archive  Mail inbox (Alex & Oakwood) 0-1.05, thread 1.1, "Archive 2 Messages" 4.5-6.2, Sarah 7.5,
                 inbox without Oakwood 9.1-10.7
App changes are 0.3 s cross-fades at 6.4 (j3) and 10.0 (j4); inside an app hard cuts and straight speed changes.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
XF = 0.3
C1, C2, C3 = "em-01-forward.mp4", "em-02-inbox.mp4", "em-03-archive.mp4"

# (file, src_in, src_out, video_in, video_out)
GROUPS = [
    [(C1, 5.6, 9.0, 0.0, 3.2),      # inbox, open Oakwood, PDF visible (j1)
     (C1, 11.3, 12.4, 3.2, 4.0),    # menu, Forward (j2)
     (C1, 17.0, 20.1, 4.0, 5.2),    # compose, typing
     (C1, 21.7, 23.3, 5.2, 6.7)],   # To: WNA Inbox, Send
    [(C2, 7.6, 9.05, 6.4, 7.6),     # WNA Inbox, Ski trip third (j3)
     (C2, 9.1, 13.9, 7.6, 9.2),     # detail, scroll to the attachment
     (C2, 15.0, 15.9, 9.2, 10.3)],  # PDF preview
    [(C3, 0.2, 1.05, 10.0, 10.6),   # Mail inbox with Oakwood (j4)
     (C3, 4.4, 6.3, 10.6, 11.5),    # Archive 2 Messages
     (C3, 9.15, 10.65, 11.5, 12.9)],  # shorter inbox
]


def cut(out):
    files = [C1, C2, C3]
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
    li = os.path.join(HERE, "..", "wna-email-to-inbox-1x1", "assets", "ui.mp4")
    subprocess.run(["cp", ui, li], check=True)
    print("copied", li)
