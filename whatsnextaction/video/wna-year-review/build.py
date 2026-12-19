#!/usr/bin/env python3
"""Generates index.html for WNA #10 Year review (Horizons): 9:16 (IG, Shorts, TikTok) and 1:1 (LinkedIn QubForge).

Variants:
  main  (this folder)              UI 0-14.4 | H13 3D 14.4-18.2 | card 18.2-23.8
  li    (../wna-year-review-1x1)   same timeline in 1:1

Voice (Julian, ../year-review/julian, Whisper-verified 16. 12.):
  j1 0.05, j2 3.3, j3 6.6, j4 10.8, j5 14.6 (H13), j6 18.4 (ends 23.3). Mixed into assets/vo.wav.
UI: iPhone screen recordings yr-01-horizons, yr-02-goal (Vladimir, thu 17. 12.); cut_ui.py after the recording.
H13: key frame and video variant to choose (Vladimir) -> assets/h13.mp4.
Music: "One Last Click" from 12.95 s, so the release (27.55 in the song) lands on j5 at 14.6; fade out 22.3-23.8.
Card: "Stress-free productivity. A system you can trust.", url, then "See you in January."
Until assets/ui.mp4 exists the phone shows a grey placeholder with the scene name.
"""
import json
import os
from string import Template

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = 23.8
H_IN, H_OUT = 14.4, 18.2
CARD = 18.2
NEXT = "See you in January."
SCENES = [(0.0, "yr-01-horizons<br>Areas of focus"), (6.4, "yr-02-goal<br>goal · Add project"),
          (10.6, "yr-02-goal<br>project · first step")]


def at(offset, starts):
    return [round(offset + s, 2) for s in starts]


# phrase id, start of each word (s), end of phrase (s), words; "*" marks a teal key word (Whisper word times + offsets)
UI = [
    ("p1a", at(0.05, [0.05, 0.47]), 0.8, ["Another", "*year."]),
    ("p1b", at(0.05, [0.76, 1.24, 1.41, 1.56, 2.21]), 3.2, ["Where", "did", "it", "actually", "*go?"]),
    ("p2", at(3.3, [0.05, 0.37, 0.65, 0.74, 1.56, 1.88, 2.04]), 6.4,
     ["Work", "got", "a", "project.", "|", "*Family", "got", "*none."]),
    ("p3a", at(6.6, [0.08, 0.28, 0.52, 0.99, 1.24]), 8.4, ["Pick", "what", "*matters", "next", "year."]),
    ("p3b", at(6.6, [1.85, 1.9, 1.95, 1.98]), 10.6, ["Give", "it", "a", "*project."]),
    ("p4", at(10.8, [0.24, 0.48, 0.89, 1.22, 1.46]), H_IN, ["One", "*first", "*step", "for", "January."]),
]
FULL_P = ("p5", at(14.6, [0.04, 0.33, 1.12, 1.24, 1.45, 1.75, 2.29]), H_OUT,
          ["One", "review.", "|", "The", "whole", "year.", "|", "*Fifteen", "*minutes."])
CARD_P = ("p6", [CARD + 0.25, CARD + 0.45] + at(18.4, [0.09, 0.1, 0.67, 0.97, 1.24]), DUR,
          ["Stress-free", "productivity.", "|", "A", "system", "you", "can", "*trust."])
URL_AT, NEXT_AT = round(18.4 + 1.87, 2), 21.6

L9 = dict(
    W=1080, H=1920,
    cap_ui="left:50px;right:50px;top:150px;height:420px;", cap_ui_fs=92,
    cap_full="left:60px;right:60px;top:1300px;height:420px;", cap_full_fs=104,
    phone="left:240px;top:610px;width:600px;height:1267px;", radius=70,
    card_logo=220, card_title_fs=84, card_url_fs=58, card_next_fs=40,
    card_cap="left:70px;right:70px;top:800px;height:340px;",
    card_logo_top=500, card_url_top=1210, card_next_top=1640,
    origin_type="50% 30%", origin_drawer="50% 30%", full_pos="50% 50%",
)
# 1:1 as #3-#8: captions left, phone right; the 3D frame keeps the face (top third of the 9:16 shot)
L1 = dict(
    W=1080, H=1080,
    cap_ui="left:40px;width:520px;top:250px;height:480px;", cap_ui_fs=64,
    cap_full="left:50px;right:50px;top:740px;height:280px;", cap_full_fs=84,
    phone="left:585px;top:50px;width:460px;height:971px;", radius=56,
    card_logo=170, card_title_fs=70, card_url_fs=50, card_next_fs=34,
    card_cap="left:60px;right:60px;top:390px;height:260px;",
    card_logo_top=170, card_url_top=690, card_next_top=930,
    origin_type="70% 30%", origin_drawer="70% 30%", full_pos="50% 30%",
)


def phrase_html(pid, words):
    # "|" forces a line break (not a word, so it has no timing)
    spans = ['<span style="flex-basis:100%;height:0"></span>' if w == "|" else
             '<span class="w%s">%s</span>' % (" key" if w.startswith("*") else "", w.lstrip("*")) for w in words]
    return '<div class="phrase" id="%s">%s</div>' % (pid, "".join(spans))


def script(has_ui):
    # calm style (Vladimir, 22. 10.): no punch-ins or flashes; soft fades UI -> 3D -> card
    js = []
    a = js.append
    a('tl.set("#phone-layer", { opacity: 1 }, 0);')
    if not has_ui:
        a('const ph = document.getElementById("ph");')
        for t, label in SCENES:
            a(f'tl.call(() => {{ ph.innerHTML = "{label}"; }}, null, {t});')
    a(f'tl.fromTo("#h3d", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power1.out", immediateRender: false }}, {H_IN - 0.1});')
    a(f'tl.fromTo("#h3d", {{ scale: 1.02 }}, {{ scale: 1.08, duration: {round(H_OUT - H_IN + 0.3, 2)}, ease: "none", immediateRender: false }}, {H_IN - 0.1});')
    a(f'tl.set("#phone-layer", {{ opacity: 0 }}, {H_IN + 0.3});')
    a(f'tl.set("#shade", {{ opacity: 1 }}, {H_IN}); tl.set("#shade", {{ opacity: 0 }}, {H_OUT + 0.2});')
    a(f'tl.fromTo("#card", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power1.out" }}, {CARD - 0.15});')
    a(f'tl.fromTo("#logo", {{ scale: 0.9, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.5, ease: "power2.out" }}, {CARD});')
    a(f'tl.fromTo("#url", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.out" }}, {URL_AT});')
    a(f'tl.fromTo("#next", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.out" }}, {NEXT_AT});')
    return "\n".join("      " + l for l in js)


def build(variant, out_dir):
    has_ui = os.path.exists(os.path.join(out_dir, "assets", "ui.mp4"))
    has_h = os.path.exists(os.path.join(out_dir, "assets", "h13.mp4"))
    h3d = (f'<video id="h3d" class="clip full" src="assets/h13.mp4" muted playsinline data-start="{round(H_IN - 0.1, 2)}" '
           f'data-duration="{round(H_OUT - H_IN + 0.3, 2)}" data-track-index="0"></video>') if has_h else \
        '<div id="h3d" class="full" style="background:#1e2a3a"></div>'
    if has_ui:
        uivideo = (f'            <video id="ui" class="clip" src="assets/ui.mp4" muted playsinline data-start="0" '
                   f'data-duration="{round(H_IN + 0.3, 2)}" data-track-index="1"></video>')
        intro = ""
    else:
        uivideo, intro = "", f'            <div id="ph">{SCENES[0][1]}</div>'
    timing = {pid: {"s": s, "e": e} for pid, s, e, _ in UI + [FULL_P, CARD_P]}
    tpl = Template(open(os.path.join(HERE, "template.html.tpl")).read())
    html = tpl.substitute(
        DUR=DUR, TIMING=json.dumps(timing), FMT=("1x1" if variant == "li" else "9x16"), NEXT=NEXT,
        UI="\n".join(phrase_html(p, w) for p, _, _, w in UI),
        FULL=phrase_html(FULL_P[0], FULL_P[3]), CARD=phrase_html(CARD_P[0], CARD_P[3]),
        HOOKCLIP=h3d, INTRO=intro, UIVIDEO=uivideo, SCRIPT=script(has_ui), **(L1 if variant == "li" else L9),
    )
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, "index.html"), "w").write(html)
    print("wrote", os.path.join(out_dir, "index.html"), "(ui.mp4)" if has_ui else "(placeholder)")


if __name__ == "__main__":
    build("main", HERE)
    build("li", os.path.join(HERE, "..", "wna-year-review-1x1"))
