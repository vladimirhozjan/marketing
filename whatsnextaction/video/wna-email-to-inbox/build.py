#!/usr/bin/env python3
"""Generates index.html for WNA #8 Email to Inbox: 9:16 (Instagram) and 1:1 (LinkedIn QubForge).

Variants:
  main  (this folder)                  UI 0-12.6 | H11 3D 12.6-15.8 | card 15.8-22.0 -> IG
  li    (../wna-email-to-inbox-1x1)    same timeline in 1:1                          -> LinkedIn QubForge

Voice (Julian, ../email-to-inbox/julian, Whisper-verified 30. 11.):
  j1 0.05, j2 3.2, j3 6.4, j4 10.0, j5 13.0 (H11), j6 16.1 (ends 20.6). Mixed into assets/vo.wav.
UI: iPhone screen recordings em-01..03 (Vladimir, wed 2. 12.): Mail forward -> WNA Inbox -> Mail archive; cut_ui.py.
H11: H11-3d-2 keyframe (Vladimir, 30. 11.), video variant to choose -> assets/h9.mp4.
Music: "One Last Click" from 14.55 s, so the release (27.55 in the song) lands on j5 at 13.0; fade out 20.5-22.0.
Card: "Get it out of your head.", url, then "Email to Inbox comes with Pro." (no next-week teaser, Vladimir 30. 11.).
Until assets/ui.mp4 exists the phone shows a grey placeholder with the scene name.
"""
import json
import os
from string import Template

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = 22.0
H9_IN, H9_OUT = 12.6, 15.8
CARD = 15.8
NEXT = "Email to Inbox comes with Pro."
SCENES = [(0.0, "em-01-forward<br>Mail · Ski trip form"), (6.4, "em-02-inbox<br>WNA Inbox · new item"),
          (10.0, "em-03-archive<br>Mail · archived")]


def at(offset, starts):
    return [round(offset + s, 2) for s in starts]


# phrase id, start of each word (s), end of phrase (s), words; "*" marks a teal key word (Whisper word times + offsets)
UI = [
    ("p1", at(0.05, [0.07, 0.30, 0.50, 0.80, 1.05, 1.23, 1.54, 1.66, 1.91]), 3.1,
     ["Half", "your", "to-do", "list", "is", "*hiding", "in", "your", "*email."]),
    ("p2", at(3.2, [0.10, 0.40, 0.53, 0.85]), 6.3, ["Forward", "it", "to", "*WhatsNextAction."]),
    ("p3", at(6.4, [0.07, 0.14, 0.48, 0.62, 0.90, 1.48, 2.21, 2.43]), 9.9,
     ["It", "lands", "in", "your", "*Inbox.", "|", "*Attachment", "and", "all."]),
    ("p4", at(10.0, [0.11, 0.47, 0.67, 1.22, 1.67, 1.89]), H9_IN,
     ["Forward", "the", "email.", "|", "*Forget", "the", "email."]),
]
FULL_P = ("p5", at(13.0, [1.24, 1.40, 1.53, 1.80]), H9_OUT, ["Not", "in", "your", "*head."])
CARD_P = ("p6", at(16.1, [0.10, 0.23, 0.38, 0.61, 0.76, 0.95]), DUR, ["Get", "it", "out", "of", "your", "*head."])
URL_AT, NEXT_AT = round(16.1 + 1.6, 2), 18.9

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
# 1:1 as #3-#6: captions left, phone right; the 3D frame keeps the face (top third of the 9:16 shot)
L1 = dict(
    W=1080, H=1080,
    cap_ui="left:40px;width:520px;top:250px;height:480px;", cap_ui_fs=64,  # 64: "WhatsNextAction." fits 520 px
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
    has_h = os.path.exists(os.path.join(out_dir, "assets", "h9.mp4"))
    h9 = (f'<video id="h9" class="clip full" src="assets/h9.mp4" muted playsinline data-start="{round(H9_IN - 0.1, 2)}" '
          f'data-duration="{round(H9_OUT - H9_IN + 0.3, 2)}" data-track-index="0"></video>') if has_h else \
        '<div id="h9" class="full" style="background:#1e2a3a"></div>'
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
    build("li", os.path.join(HERE, "..", "wna-email-to-inbox-1x1"))
