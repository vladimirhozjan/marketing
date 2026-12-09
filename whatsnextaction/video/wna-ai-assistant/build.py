#!/usr/bin/env python3
"""Generates index.html for WNA #9 AI assistant: 9:16 (IG, Shorts, TikTok) and 1:1 (LinkedIn QubForge).

Variants:
  main  (this folder)               UI 0-14.4 | H12 3D 14.4-17.6 | card 17.6-23.0
  li    (../wna-ai-assistant-1x1)   same timeline in 1:1

Voice (Julian, ../ai-assistant/julian, Whisper-verified 9. 12.):
  j1 0.05, j2 3.9, j3 6.9, j4 11.2, j5 14.8 (H12), j6 17.9 (ends 22.4). Mixed into assets/vo.wav.
UI: iPhone screen recordings ai-01-assistant, ai-02-lists (Vladimir, thu 10. 12.); cut_ui.py after the recording.
H12: key frame and video variant to choose (Vladimir) -> assets/h12.mp4.
Music: "One Last Click" from 12.75 s, so the release (27.55 in the song) lands on j5 at 14.8; fade out 21.5-23.0.
Card: "Know your next action.", url, then "The assistant comes with every plan." (no next-week teaser).
Until assets/ui.mp4 exists the phone shows a grey placeholder with the scene name.
"""
import json
import os
from string import Template

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = 23.0
H_IN, H_OUT = 14.4, 17.6
CARD = 17.6
NEXT = "The assistant comes with every plan."
SCENES = [(0.0, "ai-01-assistant<br>message in the field"), (3.9, "ai-01-assistant<br>Send · steps"),
          (6.9, "ai-01-assistant<br>reply · Changes"), (11.2, "ai-02-lists<br>Next Actions · New Year's Eve")]


def at(offset, starts):
    return [round(offset + s, 2) for s in starts]


# phrase id, start of each word (s), end of phrase (s), words; "*" marks a teal key word (Whisper word times + offsets)
# The captions are the on-screen lines of the script, shorter than the voice ("And", "Just", "The assistant", "Your head is").
UI = [
    ("p1a", at(0.05, [0.09, 0.25, 0.66, 0.82, 1.07]), 1.9, ["Two", "weeks", "to", "the", "*holidays."]),
    ("p1b", at(0.05, [2.09, 2.29, 2.42, 2.69, 2.82, 3.09]), 3.85, ["All", "of", "it", "in", "your", "*head."]),
    ("p2", at(3.9, [0.22, 0.35, 0.50, 0.60, 0.75, 0.85]), 6.8, ["Say", "it", "the", "way", "it", "*comes."]),
    ("p3", at(6.9, [0.18, 0.77, 1.02, 1.14, 1.38, 1.62]), 11.1, ["It", "sorts", "it", "into", "your", "*system."]),
    ("p4", at(11.2, [0.06, 0.35, 0.73, 1.01, 1.24, 1.53]), H_IN, ["Every", "thing", "gets", "its", "*next", "*step."]),
]
FULL_P = ("p5", at(14.8, [0.64, 0.91, 1.02, 1.19]), H_OUT, ["*Free", "for", "the", "holidays."])
CARD_P = ("p6", at(17.9, [0.03, 0.35, 0.70, 1.05]), DUR, ["Know", "your", "*next", "*action."])
URL_AT, NEXT_AT = round(17.9 + 1.72, 2), 20.8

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
    has_h = os.path.exists(os.path.join(out_dir, "assets", "h12.mp4"))
    h3d = (f'<video id="h3d" class="clip full" src="assets/h12.mp4" muted playsinline data-start="{round(H_IN - 0.1, 2)}" '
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
    build("li", os.path.join(HERE, "..", "wna-ai-assistant-1x1"))
