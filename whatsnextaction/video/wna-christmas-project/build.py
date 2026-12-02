#!/usr/bin/env python3
"""Generates index.html for WNA #7 Christmas is a project: 9:16 (Instagram, YouTube Shorts, TikTok) and 1:1 (LinkedIn QubForge).

Variants:
  main  (this folder)                     UI 0-13.85 | H10 3D 13.85-17.6 | card 17.6-23.5 -> IG, Shorts, TikTok
  li    (../wna-christmas-project-1x1)    same timeline in 1:1                           -> LinkedIn QubForge

Voice (Julian, ../christmas-project/julian, Whisper-verified 24. 11.):
  j1 0.05, j2 3.35, j3 6.55, j4 10.65, j5 14.0 (H10), j6 17.85 (ends ~22.35). Mixed into assets/vo.wav.
Word times: Whisper words corrected with silence detection (j1, j2, j3, j5, j6 have clear pauses).
UI: desktop web recording (Vladimir, wed 25. 11.), map in tree view, filled live over MCP; cut_ui.py crops
  the map to the screen frame (no phone: desktop browser window, ✅ Vladimir 24. 11.).
H10: H10-3d-3 keyframe ✅ (Vladimir, 24. 11.), video variant to choose -> assets/h10.mp4.
Music: "One Last Click" from 13.55 s, so the release (27.55 in the song) lands on j5 at 14.0; fade out 22.0-23.5.
Card: no next-week teaser, as short as possible (✅ Vladimir, 24. 11.).
Until assets/ui.mp4 exists the screen shows a grey placeholder with the scene name.
"""
import json
import os
from string import Template

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = 23.5
H_IN, H_OUT = 13.85, 17.6
CARD = 17.6
SCENES = [(0.0, "xp-01-project<br>Christmas · Brainstorm"), (3.35, "map fills in live<br>Gifts · Food · Travel · Home"),
          (10.65, "xp-03-turn<br>Turn into actions → backlog")]


def at(offset, starts):
    return [round(offset + s, 2) for s in starts]


# phrase id, start of each word (s), end of phrase (s), words; "*" marks a teal key word; "|" line break
UI = [
    ("p1", at(0.05, [0.07, 0.71, 0.91, 0.95, 1.10, 1.75, 1.91, 2.16, 2.28, 2.40, 2.52, 2.64, 2.80]), 3.3,
     ["Christmas", "is", "a", "*month", "away.", "|", "How", "much", "of", "it", "is", "in", "your", "*head?"]),
    ("p2", at(3.35, [0.04, 0.24, 0.35, 0.45, 1.45, 1.77, 2.15, 2.35, 2.64]), 6.45,
     ["Make", "it", "a", "*project.", "|", "Every", "idea", "on", "*one", "*map."]),
    ("p3", at(6.55, [2.26, 2.55, 3.17, 3.40]), 10.5, ["No", "*order.", "|", "No", "*judging."]),
    ("p4", at(10.65, [0.58, 0.89, 1.88, 2.37, 2.73]), H_IN, ["One", "*click.", "|", "Ideas", "become", "*steps."]),
]
FULL_P = ("p5", at(14.0, [2.15, 2.57, 2.84, 2.97, 3.10]), H_OUT, ["Nothing", "left", "in", "your", "*head."])
CARD_P = ("p6", at(17.85, [0.0, 0.22, 0.44, 0.67]), DUR, ["Know", "your", "next", "*action."])
URL_AT = round(17.85 + 1.63, 2)

# 9:16: captions on top, desktop window (crop without sidebar, 1280x976) in a browser frame below
L9 = dict(
    W=1080, H=1920,
    cap_ui="left:40px;right:40px;top:170px;height:420px;", cap_ui_fs=66,
    cap_full="left:60px;right:60px;top:1300px;height:420px;", cap_full_fs=104,
    phone="left:60px;top:690px;width:960px;height:737px;", radius=28,
    card_logo=220, card_title_fs=84, card_url_fs=58, card_next_fs=40,
    card_cap="left:70px;right:70px;top:800px;height:340px;",
    card_logo_top=500, card_url_top=1210, card_next_top=1640,
    origin_type="50% 50%", origin_drawer="50% 50%", full_pos="50% 50%",
)
# 1:1: captions on top, window frame below (the map is wide); the 3D frame keeps the face (top third of the 9:16 shot)
L1 = dict(
    W=1080, H=1080,
    cap_ui="left:60px;right:60px;top:40px;height:250px;", cap_ui_fs=58,
    cap_full="left:50px;right:50px;top:740px;height:280px;", cap_full_fs=84,
    phone="left:90px;top:320px;width:900px;height:691px;", radius=24,
    card_logo=170, card_title_fs=76, card_url_fs=50, card_next_fs=34,
    card_cap="left:60px;right:60px;top:390px;height:260px;",
    card_logo_top=170, card_url_top=690, card_next_top=930,
    origin_type="50% 50%", origin_drawer="50% 50%", full_pos="50% 30%",
)


def phrase_html(pid, words):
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
    a(f'tl.fromTo("#h9", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power1.out", immediateRender: false }}, {H_IN - 0.1});')
    a(f'tl.fromTo("#h9", {{ scale: 1.02 }}, {{ scale: 1.08, duration: {round(H_OUT - H_IN + 0.3, 2)}, ease: "none", immediateRender: false }}, {H_IN - 0.1});')
    a(f'tl.set("#phone-layer", {{ opacity: 0 }}, {H_IN + 0.3});')
    a(f'tl.set("#shade", {{ opacity: 1 }}, {H_IN}); tl.set("#shade", {{ opacity: 0 }}, {H_OUT + 0.2});')
    a(f'tl.fromTo("#card", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power1.out" }}, {CARD - 0.15});')
    a(f'tl.fromTo("#logo", {{ scale: 0.9, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.5, ease: "power2.out" }}, {CARD});')
    a(f'tl.fromTo("#url", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.out" }}, {URL_AT});')
    return "\n".join("      " + l for l in js)


def build(variant, out_dir):
    has_ui = os.path.exists(os.path.join(out_dir, "assets", "ui.mp4"))
    has_h = os.path.exists(os.path.join(out_dir, "assets", "h10.mp4"))
    hclip = (f'<video id="h9" class="clip full" src="assets/h10.mp4" muted playsinline data-start="{round(H_IN - 0.1, 2)}" '
             f'data-duration="{round(H_OUT - H_IN + 0.3, 2)}" data-track-index="0"></video>') if has_h else \
        '<div id="h9" class="full" style="background:#3b2a1a"></div>'
    if has_ui:
        uivideo = (f'            <video id="ui" class="clip" src="assets/ui.mp4" muted playsinline data-start="0" '
                   f'data-duration="{round(H_IN + 0.3, 2)}" data-track-index="1"></video>')
        intro = ""
    else:
        uivideo, intro = "", f'            <div id="ph">{SCENES[0][1]}</div>'
    timing = {pid: {"s": s, "e": e} for pid, s, e, _ in UI + [FULL_P, CARD_P]}
    tpl = Template(open(os.path.join(HERE, "template.html.tpl")).read())
    html = tpl.substitute(
        DUR=DUR, TIMING=json.dumps(timing), FMT=("1x1" if variant == "li" else "9x16"), NEXT="",
        UI="\n".join(phrase_html(p, w) for p, _, _, w in UI),
        FULL=phrase_html(FULL_P[0], FULL_P[3]), CARD=phrase_html(CARD_P[0], CARD_P[3]),
        HOOKCLIP=hclip, INTRO=intro, UIVIDEO=uivideo, SCRIPT=script(has_ui), **(L1 if variant == "li" else L9),
    )
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, "index.html"), "w").write(html)
    print("wrote", os.path.join(out_dir, "index.html"), "(ui.mp4)" if has_ui else "(placeholder)", "(h10)" if has_h else "(no h10)")


if __name__ == "__main__":
    build("main", HERE)
    build("li", os.path.join(HERE, "..", "wna-christmas-project-1x1"))
