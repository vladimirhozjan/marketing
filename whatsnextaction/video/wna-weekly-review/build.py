#!/usr/bin/env python3
"""Generates index.html for WNA #6 Weekly Review: 9:16 (Instagram, YouTube Shorts) and 1:1 (LinkedIn QubForge).

Variants:
  main  (this folder)                UI 0-10.6 | H9 3D 10.6-14.4 | card 14.4-21.5 -> IG, Shorts
  li    (../wna-weekly-review-1x1)   same timeline in 1:1                         -> LinkedIn QubForge

Voice (Julian, ../weekly-review/julian, Whisper-verified 18. 11.; j3 shortened by Vladimir 18. 11.):
  j1 0.05, j2 3.55 (on the Start tap), j3 6.25, j4 8.35 (on Complete), j5 10.85 (H9), j6 14.80 (ends 19.68)
UI scenes (cut_ui.py after the thu 19. 11. recordings): wr-01 0-5.95 | wr-02 5.95-8.2 | wr-03 8.2-10.6
H9: H9-video-2 0.2-4.0 s, laptop logo removed with delogo (3 time windows), assets/h9.mp4.
Music: "One Last Click" from 16.7 s, so the release (27.55 in the song) lands on j5 at 10.85; fade out 20.0-21.5.
Until assets/ui.mp4 exists the phone shows a grey placeholder with the scene name.
"""
import json
import os
from string import Template

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = 21.5
H9_IN, H9_OUT = 10.6, 14.4
CARD = 14.4
NEXT = "Next week: Sunday night, one place for it all."
SCENES = [(0.0, "wr-01-start<br>Weekly Review · Start"), (5.95, "wr-02-steps<br>6 of 6"),
          (8.2, "wr-03-complete<br>Your system is current.")]


def at(offset, starts):
    return [round(offset + s, 2) for s in starts]


# phrase id, start of each word (s), end of phrase (s), words; "*" marks a teal key word (Whisper word times + offsets)
UI = [
    ("p1", at(0.05, [0.16, 0.82, 1.13, 1.90, 2.11, 2.64, 2.92, 3.06]), 3.5,
     ["Friday,", "*5", "*pm.", "What", "*slipped", "through", "this", "week?"]),
    ("p2", at(3.55, [0.08, 0.48, 1.43, 1.71]), 6.1, ["*15", "minutes.", "Six", "lists."]),
    ("p3", at(6.25, [0.04, 0.20, 0.46, 0.59]), 8.2, ["One", "look", "at", "*everything."]),
    ("p4", at(8.35, [0.02, 0.52, 1.11, 1.51]), H9_IN, ["Nothing", "*hidden.", "Nothing", "*forgotten."]),
]
FULL_P = ("p5", at(10.85, [0.07, 0.35, 0.56, 1.38, 1.43, 1.84, 1.97]), H9_OUT,
          ["Close", "the", "laptop.", "The", "*weekend", "is", "*yours."])
# card: tagline, "Stress-free productivity." appears with the card, the rest on Julian's words
CARD_P = ("p6", [CARD + 0.25, CARD + 0.45] + at(14.80, [0.08, 0.10, 0.77, 1.01, 1.31]), DUR,
          ["Stress-free", "productivity.", "|", "A", "system", "you", "can", "*trust."])
URL_AT, NEXT_AT = round(14.80 + 1.84, 2), 18.4

L9 = dict(
    W=1080, H=1920,
    cap_ui="left:60px;right:60px;top:170px;height:400px;", cap_ui_fs=100,
    cap_full="left:60px;right:60px;top:1300px;height:420px;", cap_full_fs=104,
    phone="left:240px;top:610px;width:600px;height:1267px;", radius=70,
    card_logo=220, card_title_fs=84, card_url_fs=58, card_next_fs=40,
    card_cap="left:70px;right:70px;top:800px;height:340px;",
    card_logo_top=500, card_url_top=1210, card_next_top=1640,
    origin_type="50% 30%", origin_drawer="50% 30%", full_pos="50% 50%",
)
# 1:1 as #3/#4/#5: captions left, phone right; the 3D frame keeps the face (top third of the 9:16 shot)
L1 = dict(
    W=1080, H=1080,
    cap_ui="left:40px;width:520px;top:250px;height:480px;", cap_ui_fs=84,
    cap_full="left:50px;right:50px;top:740px;height:280px;", cap_full_fs=84,
    phone="left:585px;top:50px;width:460px;height:971px;", radius=56,
    card_logo=170, card_title_fs=76, card_url_fs=50, card_next_fs=34,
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
    a(f'tl.fromTo("#h9", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power1.out", immediateRender: false }}, {H9_IN - 0.1});')
    a(f'tl.fromTo("#h9", {{ scale: 1.02 }}, {{ scale: 1.08, duration: {round(H9_OUT - H9_IN + 0.3, 2)}, ease: "none", immediateRender: false }}, {H9_IN - 0.1});')
    a(f'tl.set("#phone-layer", {{ opacity: 0 }}, {H9_IN + 0.3});')
    a(f'tl.set("#shade", {{ opacity: 1 }}, {H9_IN}); tl.set("#shade", {{ opacity: 0 }}, {H9_OUT + 0.2});')
    a(f'tl.fromTo("#card", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power1.out" }}, {CARD - 0.15});')
    a(f'tl.fromTo("#logo", {{ scale: 0.9, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.5, ease: "power2.out" }}, {CARD});')
    a(f'tl.fromTo("#url", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.out" }}, {URL_AT});')
    a(f'tl.fromTo("#next", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.out" }}, {NEXT_AT});')
    return "\n".join("      " + l for l in js)


def build(variant, out_dir):
    has_ui = os.path.exists(os.path.join(out_dir, "assets", "ui.mp4"))
    h9 = (f'<video id="h9" class="clip full" src="assets/h9.mp4" muted playsinline data-start="{round(H9_IN - 0.1, 2)}" '
          f'data-duration="{round(H9_OUT - H9_IN + 0.3, 2)}" data-track-index="0"></video>')
    if has_ui:
        uivideo = (f'            <video id="ui" class="clip" src="assets/ui.mp4" muted playsinline data-start="0" '
                   f'data-duration="{round(H9_IN + 0.3, 2)}" data-track-index="1"></video>')
        intro = ""
    else:
        uivideo, intro = "", f'            <div id="ph">{SCENES[0][1]}</div>'
    timing = {pid: {"s": s, "e": e} for pid, s, e, _ in UI + [FULL_P, CARD_P]}
    tpl = Template(open(os.path.join(HERE, "template.html.tpl")).read())
    html = tpl.substitute(
        DUR=DUR, TIMING=json.dumps(timing), FMT=("1x1" if variant == "li" else "9x16"), NEXT=NEXT,
        UI="\n".join(phrase_html(p, w) for p, _, _, w in UI),
        FULL=phrase_html(FULL_P[0], FULL_P[3]), CARD=phrase_html(CARD_P[0], CARD_P[3]),
        HOOKCLIP=h9, INTRO=intro, UIVIDEO=uivideo, SCRIPT=script(has_ui), **(L1 if variant == "li" else L9),
    )
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, "index.html"), "w").write(html)
    print("wrote", os.path.join(out_dir, "index.html"), "(ui.mp4)" if has_ui else "(placeholder)")


if __name__ == "__main__":
    build("main", HERE)
    build("li", os.path.join(HERE, "..", "wna-weekly-review-1x1"))
