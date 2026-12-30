import json, sys, importlib, os, shutil, re
from kit import *
from script_units import est, GAP
V = importlib.import_module("videos." + sys.argv[1]); SCENES = V.SCENES; VID = V.VID
import course_config as CFG
STORY = getattr(CFG, "STYLE", "story") == "story"   # "story": acted scenes (motion.py). "classic": the original header, pills and dot-grid stage
COURSE = CFG.COURSE_CRUMB
# ---------- cue timing (estimated now; replaced by real clip lengths when audio exists) ----------
from cuts import CUTS, HOLDS, is_cut
real = {}
for _f in (f"audio/{VID}_cues2.json", f"audio/{VID}_cues.json"):   # tight per-sentence clips first
    try: real = json.load(open(_f)); break
    except FileNotFoundError: pass
for (_k, _i), _v in HOLDS.get(VID, {}).items(): real[f"{_k}_{_i:02d}"] = float(_v)
for _k, _ix in CUTS.get(VID, {}).items():
    for _i in _ix: real[f"{_k}_{_i:02d}"] = 0.0
LEAD = 0.45
cues, win, t = {}, {}, 0.0
for key, title, ss in SCENES:
    start = t
    if key == "title": t = 2.2
    elif key == "card": t += 4.0 if t == 0 else 4.0
    elif key == "end": t += 0.6
    else: t += LEAD
    cs = []
    for i, s in enumerate(ss):
        d = real.get(f"{key}_{i:02d}", est(s))
        cs.append(round(t, 2))
        if not is_cut(VID, key, i): t += d + GAP
    if key == "title": t += 1.2
    if key == "end": t += 5.0
    if key not in ("title","card","end"): t += LEAD
    cues[key] = cs; win[key] = (round(start,2), round(t,2))
TOTAL = round(t, 2)
json.dump({"cues": cues, "windows": win, "total": TOTAL}, open(f"timing_{VID}.json","w"), indent=1)
_used = set()
C = lambda k, i: (_used.add((k, i)), cues[k][i])[1]

css, html, js = [], [], []
def tl(s): js.append(s)
def fadein(sel, at, d=0.6, y=24): tl(f'tl.set("{sel}",{{opacity:0}},0);'); tl(f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"power2.out",immediateRender:false}},{at:.2f});')
def fadeout(sel, at, d=0.5): tl(f'tl.to("{sel}",{{opacity:0,duration:{d},ease:"power1.inOut"}},{at:.2f});')
def show(sel, at, d=0.5): tl(f'tl.to("{sel}",{{opacity:1,duration:{d},ease:"power1.inOut"}},{at:.2f});')
def pop(sel, at): tl(f'tl.set("{sel}",{{opacity:0}},0);'); tl(f'tl.fromTo("{sel}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(1.7)",transformOrigin:"50% 50%",immediateRender:false}},{at:.2f});')
def move(sel, at, d=0.8, **kw):
    props = ",".join(f"{k}:{v}" for k, v in kw.items())
    tl(f'tl.to("{sel}",{{{props},duration:{d},ease:"power2.inOut"}},{at:.2f});')
def label(id, x, y, text, size=36, w=400, color=INK, weight=700, align="center"):
    return f'<div id="{id}" class="lbl op0" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-weight:{weight};text-align:{align}">{text}</div>'

# ---------- shell ----------
css.append(f"""
@font-face{{font-family:"EB Garamond";src:url(assets/eb-garamond-latin-500-normal.woff2) format("woff2");font-weight:500}}
@font-face{{font-family:"EB Garamond";src:url(assets/eb-garamond-latin-400-normal.woff2) format("woff2");font-weight:400}}
html,body{{margin:0;background:{BG}}} body{{font-family:Inter,sans-serif;color:{INK}}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:{BG}}}
.layer{{position:absolute;inset:0;opacity:0}} .op0{{opacity:0}} .lbl{{position:absolute;line-height:1.2}}
.stage{{position:absolute;inset:0;background:{BG};
  background-image:radial-gradient(circle,#C9D3E6 1.6px,transparent 1.8px);background-size:44px 44px;background-position:22px 22px}}
.glow1{{position:absolute;left:-200px;top:40px;width:1000px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(20,40,90,.06),rgba(20,40,90,0) 70%)}}
.glow2{{position:absolute;right:-250px;bottom:-300px;width:1100px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(179,31,35,.06),rgba(179,31,35,0) 70%)}}
.floor{{position:absolute;left:0;right:0;top:900px;height:180px;background:linear-gradient(#E6EBF4,#EDF1F7);border-top:2px solid #DCE3EF}}
#hdr{{position:absolute;left:0;top:0;width:1920px;height:96px;background:#fff;box-shadow:0 1px 0 #E3E8F1;opacity:0;z-index:20}}
#hdr img{{position:absolute;left:46px;top:14px;height:68px}}
#hdr .crumb{{position:absolute;right:56px;top:16px;font-size:20px;font-weight:700;letter-spacing:.16em;color:{RED}}}
#hdr .st{{position:absolute;right:56px;top:46px;font-size:30px;font-weight:600;color:{NAVY};opacity:0;white-space:nowrap}}
#hdr .rl{{position:absolute;right:0;top:94px;width:360px;height:3px;background:linear-gradient(90deg,rgba(179,31,35,0),{RED})}}
#prog{{position:absolute;left:0;bottom:0;width:1920px;height:8px;background:#DDE3EE;z-index:20}}
#prog i{{position:absolute;left:0;top:0;height:8px;width:1920px;background:{RED};transform-origin:0 0;transform:scaleX(0)}}
.navy{{position:absolute;inset:0;background:linear-gradient(135deg,#1F3568,#14285A)}}
.grid{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.03) 0 2px,transparent 2px 120px),repeating-linear-gradient(90deg,rgba(255,255,255,.03) 0 2px,transparent 2px 120px)}}
.tc-panel{{position:absolute;left:0;top:0;width:1240px;height:1080px;background:linear-gradient(160deg,#21386E,#14285A);clip-path:polygon(0 0,100% 0,88% 100%,0 100%)}}
.tc-edge{{position:absolute;left:0;top:0;width:1262px;height:1080px;background:{RED};clip-path:polygon(98.3% 0,100% 0,88% 100%,86.4% 100%)}}
.tc-kick{{position:absolute;left:112px;font-size:27px;font-weight:700;letter-spacing:.32em;color:#E8837F}}
.tc-title{{position:absolute;left:110px;font-family:"EB Garamond";font-weight:500;font-size:88px;line-height:1.06;color:#fff}}
.tc-bar{{position:absolute;left:112px;width:80px;height:4px;background:{RED}}}
.tc-sub{{position:absolute;left:112px;font-size:32px;font-weight:600;color:#fff}} .tc-sub2{{position:absolute;left:112px;font-size:26px;color:#A9B7D6}}
.tc-ring{{position:absolute;border-radius:50%;border:2px solid #E7ECF4}}
.tc-logo{{position:absolute;left:1340px;top:410px;width:470px}}
.ekg{{position:absolute;left:0;top:860px}}
""")
ekg = ('<svg class="ekg" width="1100" height="80" viewBox="0 0 1100 80"><path d="M0 50 H180 l20 -40 l20 70 l18 -30 H400 l12 -14 l12 24 H600 l14 -22 l10 34 l12 -12 H1020" '
       f'fill="none" stroke="rgba(255,255,255,.18)" stroke-width="3"/><path id="ekg-red" d="M580 50 H660 l14 -22 l10 34 l12 -12 H760" fill="none" stroke="#E8837F" stroke-width="3"/></svg>')
def title_card(id, kicker, title_html, sub, sub2):
    return (f'<div id="{id}" class="layer"><div class="stage" style="background:#fff;background-image:none"></div>'
            f'<div class="tc-ring" style="left:1235px;top:205px;width:680px;height:680px"></div><div class="tc-ring" style="left:1335px;top:305px;width:480px;height:480px"></div>'
            f'<img class="tc-logo" src="assets/aw-logo.png"><div class="tc-edge"></div><div class="tc-panel">{ekg}'
            f'<div class="tc-kick" style="top:250px">{kicker}</div><div class="tc-title" style="top:310px">{title_html}</div>'
            f'<div class="tc-bar" style="top:{560 if title_html.count("<br>")<2 else 650}px"></div>'
            f'<div class="tc-sub" style="top:{590 if title_html.count("<br>")<2 else 680}px">{sub}</div><div class="tc-sub2" style="top:{638 if title_html.count("<br>")<2 else 728}px">{sub2}</div></div></div>')

if STORY:   # motion.py writes into this file's lists, and its helpers become available to the scene files
    import motion
    css.extend(motion.css); motion.css, motion.html, motion.js = css, html, js
    globals().update({n_: v_ for n_, v_ in vars(motion).items() if not n_.startswith("__") and n_ not in ("css", "html", "js", "C", "T", "L", "V")})

# Title card
if "title" in win and STORY: MODULE_CARD("title", CFG.TITLE_KICKER, CFG.TITLE_HTML, CFG.TITLE_SUB, *win["title"])
elif "title" in win:
    html.append(title_card("title",CFG.TITLE_KICKER,CFG.TITLE_HTML,CFG.TITLE_SUB,CFG.REGION))
    a, b = win["title"]; tl(f'tl.to("#title",{{opacity:1,duration:.01}},0);'); fadein("#title .tc-panel", 0.0, 0.9, 0)
    fadeout("#title", b - 0.6, 0.6)

# Module card
a, b = win["card"]
if STORY: MODULE_CARD("card", V.KICK, V.MODTITLE, CFG.COURSE_FULL, a, b)
else: html.append(title_card("card",V.KICK,V.MODTITLE,CFG.COURSE_FULL,CFG.REGION))
if STORY: pass
elif a == 0: tl(f'tl.to("#card",{{opacity:1,duration:.01}},0);'); fadein("#card .tc-panel", 0.0, 0.9, 0)
else: show("#card", a, 0.6)
if not STORY: fadeout("#card", b - 0.5)

for _f in V.CODE: exec(open(_f).read())

# ---------- end card ----------
a, b = win["end"]
html.append(f'<div id="end" class="layer"><div class="navy"></div><div class="grid"></div>'
            f'<div class="lbl" style="left:0;right:0;top:280px;text-align:center;font-size:34px;font-weight:700;letter-spacing:.32em;color:#E8837F">{V.NEXT[0]}</div>'
            f'<div class="lbl" style="left:0;right:0;top:350px;text-align:center;font-family:EB Garamond;font-weight:500;font-size:96px;line-height:1.08;color:#fff">{V.NEXT[1]}</div>'
            f'<div style="position:absolute;left:912px;top:612px;width:96px;height:4px;background:{RED}"></div>'
            f'<div style="position:absolute;left:760px;top:680px;width:400px;height:210px;background:#EEF1F6;border-radius:24px;box-shadow:0 20px 50px rgba(0,0,0,.35)">'
            f'<img src="assets/aw-logo.png" style="position:absolute;left:60px;top:44px;width:280px"></div></div>')
show("#end", a, 0.7)

# header + progress (visible during content scenes)
crumbs = {k_: V.CRUMB(k_) for k_, t_, s_ in SCENES if k_ not in ("title","card","end")}
hdr = '<div id="hdr"><img src="assets/aw-logo.png"><div class="rl"></div>'
for key, title, ss in SCENES:
    if key in crumbs:
        hdr += f'<div id="crumb-{key}" class="crumb op0">{crumbs[key]}</div><div id="st-{key}" class="st">{title}</div>'
        a, b = win[key]; show(f"#crumb-{key}, #st-{key}", a, 0.4); fadeout(f"#crumb-{key}, #st-{key}", b - 0.5, 0.4)
hdr += "</div>"
built = list(crumbs)
for key in built:
    if STORY: break          # story scenes carry their own kicker and logo
    a, b = win[key]; show("#hdr", a, 0.4); fadeout("#hdr", b - 0.5, 0.4)
# ---------- active scene changes: content frames slide in from the right and out to the left ----------
_lay = set(re.findall(r'<div id="([^"]+)" class="layer"', "".join(html))) - {"title", "card", "end"}
_ev = []
for _ln in list(js):
    _m = re.match(r'tl\.to\("#([\w-]+)",\{opacity:(1|0),duration:[\d.]+,ease:"power1\.inOut"\},([\d.]+)\);$', _ln)
    if _m and _m.group(1) in _lay:
        _id, _o, _at = _m.group(1), _m.group(2), float(_m.group(3))
        if _o == "1": tl(f'tl.fromTo("#{_id}",{{x:70}},{{x:0,duration:.75,ease:"power2.out",immediateRender:false}},{_at:.2f});')
        else: tl(f'tl.to("#{_id}",{{x:-70,duration:.55,ease:"power2.in"}},{_at:.2f});')
# ---------- automatic beats: no content shot sits still for more than ~6 s outside the reading holds ----------
_hold = []
for _k, _t, _ss in SCENES:
    for _i, _s in enumerate(_ss):
        if _s.startswith("<<"): _hold.append((cues[_k][_i] - 0.5, cues[_k][_i] + real.get(f"{_k}_{_i:02d}", est(_s)) + 0.5))
_cw = [(a_, b_) for k_, (a_, b_) in win.items() if k_ not in ("title", "card", "end")]
_reveal, _times = [], set()
for _ln in js:
    _m = re.search(r',\s*([\d.]+)\);$', _ln)
    if not _m or _ln.startswith('tl.set') or 'ease:"none"' in _ln: continue
    _t = float(_m.group(1)); _times.add(round(_t, 2))
    _r = re.match(r'tl\.fromTo\("(#[\w-]+)",\{(?:opacity:0|scale:0)', _ln)
    if _r and _r.group(1)[1:] not in _lay: _reveal.append((_t, _r.group(1)))
if STORY: _reveal = []   # story scenes never rely on automatic pulses
_reveal.sort(); _times = sorted(_times); _beats = 0
for _a, _b in zip(_times, _times[1:]):
    if _b - _a <= 6.0 or not any(a_ <= _a < b_ for a_, b_ in _cw): continue
    _t = _a + 3.0
    while _t < _b - 2.0:
        if not any(h0 <= _t <= h1 for h0, h1 in _hold):
            _c = [s_ for t_, s_ in _reveal if t_ < _t - 1.0 and any(a_ <= t_ < b_ and a_ <= _t < b_ for a_, b_ in _cw)]
            if _c:
                tl(f'tl.to("{_c[-1]}",{{scale:1.07,duration:.4,ease:"sine.inOut",yoyo:true,repeat:1,transformOrigin:"50% 50%"}},{_t:.2f});'); _beats += 1
        _t += 4.5
print("auto beats", _beats)
print("VISUALS ON CUT SENTENCES", sorted(x for x in _used if is_cut(VID, *x)))
tl(f'tl.fromTo("#prog i",{{scaleX:0}},{{scaleX:1,duration:{TOTAL},ease:"none"}},0);')

doc_ = f"""<!doctype html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080">
<title>America West: {CFG.COURSE_CRUMB.title()}, {VID}</title><script src="assets/gsap.min.js"></script><style>{''.join(css)}</style></head><body>
<div id="root" data-composition-id="{VID}" data-start="0" data-width="1920" data-height="1080" data-duration="{TOTAL}">
<div class="stage"></div><div class="glow1"></div><div class="glow2"></div>{''.join(html)}{hdr}<div id="prog"><i></i></div></div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
tl.to({{}},{{duration:.01}},{TOTAL-0.01});
window.__timelines["{VID}"]=tl;</script></body></html>"""
os.makedirs(f"comp_{VID}/assets", exist_ok=True)
for f_ in os.listdir("assets"): shutil.copy(f"assets/{f_}", f"comp_{VID}/assets/{f_}")
open(f"comp_{VID}/index.html","w").write(doc_)
print("total", TOTAL, "built", built)
