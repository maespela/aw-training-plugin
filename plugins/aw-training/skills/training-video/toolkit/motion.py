"""America West motion system ("story" style). Pictures act out the point; text has one fixed place and never floats.

Grid (1920x1080): scene 0-1120 with a curved edge, text column 1208-1832. No text below y=950 (captions sit there).
build.py points `css`, `html` and `js` at its own lists. Every animation is a finite, seek-safe tween at an absolute time.
"""
import re
from kit import *
import kit
SKY="#E6EDF7"; DISC="#F6F9FD"; FAR="#D9E3F1"; MID="#CCD8EA"; GROUND="#D3DDEB"; SOFT="#F3F6FB"; SUB="#5A6B85"; HAIR="#DDE4EF"; SALMON="#F0A09C"
TX, TW = 1208, 624            # text column
css, html, js = [], [], []
def tl(s):
    # a fromTo must pivot on the same point at both ends, or the element drifts
    m = re.search(r'svgOrigin:(?:"[^"]+"|\'[^\']+\')', s)
    if m and s.startswith("tl.fromTo") and s.count("svgOrigin") == 1: s = re.sub(r'^(tl\.fromTo\("[^"]+",\{)', lambda k: k.group(1) + m.group(0) + ",", s)
    js.append(s)
def hide0(sel): tl(f'tl.set("{sel}",{{opacity:0}},0);')
def fade(sel, at, d=.5, x=0, y=0):
    hide0(sel); tl(f'tl.fromTo("{sel}",{{opacity:0,x:{x},y:{y}}},{{opacity:1,x:0,y:0,duration:{d},ease:"power2.out",immediateRender:false}},{at:.2f});')
def out(sel, at, d=.35): tl(f'tl.to("{sel}",{{opacity:0,duration:{d},ease:"power1.in"}},{at:.2f});')
def pop(sel, at): hide0(sel); tl(f'tl.fromTo("{sel}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"power3.out",transformOrigin:"50% 50%",immediateRender:false}},{at:.2f});')
def to(sel, at, props, d=.6, ease="power2.inOut"): tl(f'tl.to("{sel}",{{{props},duration:{d},ease:"{ease}"}},{at:.2f});')

css.append(f"""
@font-face{{font-family:"EB Garamond";src:url(assets/eb-garamond-latin-500-normal.woff2) format("woff2");font-weight:500}}
@font-face{{font-family:Inter;src:url(assets/Inter-400.woff2) format("woff2");font-weight:400}}
@font-face{{font-family:Inter;src:url(assets/Inter-700.woff2) format("woff2");font-weight:700}}
html,body{{margin:0;background:#fff}} *{{box-sizing:border-box}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:#fff;font-family:Inter,sans-serif;color:{INK}}}
.layer,.fill{{position:absolute;inset:0}} .layer{{opacity:0;background:#fff}}
.scene{{position:absolute;left:0;top:0;width:1120px;height:1080px;overflow:hidden;background:{SKY}}}
.text{{display:block}}
.kick{{position:absolute;left:{TX}px;top:74px;height:28px;line-height:28px;font-size:20px;font-weight:700;letter-spacing:.14em;color:{RED};white-space:nowrap}}
.logo{{position:absolute;right:88px;top:60px;height:56px}}
.head{{position:absolute;left:{TX}px;width:{TW}px;font-family:"EB Garamond";font-weight:500;font-size:72px;line-height:1.06;color:{NAVY}}}
.say>span,.head,.pt{{text-wrap:balance}}
.say{{position:absolute;left:{TX}px;width:{TW}px}} .say>b{{display:block;font-size:22px;letter-spacing:.12em;color:{SUB};margin-bottom:14px}}
.say>span{{display:block;font-family:"EB Garamond";font-weight:500;font-size:50px;line-height:1.16;color:{NAVY}}}
""")
FLOOR = 915
from kit import shadow, SKINS, GREY
SH = {"navy":NAVY,"grey":"#8C9CBC","red":RED,"green":"#3E7D5E","light":"#9AA8C4","teal":"#3F7A86","plum":"#6C6A94"}
def rot(sel, at, deg, o, d=.6, ease="power2.inOut"): tl(f'tl.to("{sel}",{{rotation:{deg},svgOrigin:"{o}",duration:{d},ease:"{ease}"}},{at:.2f});')
def vis(sel, at, v): tl(f'tl.set("{sel}",{{opacity:{v}}},{at:.2f});')
def loop(sel, a, z, props, per, ease="sine.inOut"):
    n = int((z - a) / per) - 1
    if n > 0: tl(f'tl.to("{sel}",{{{props},duration:{per},ease:"{ease}",yoyo:true,repeat:{n}}},{a:.2f});')
def _arm(id, side, x, sh, sk, bare=False, prop="", marks=""):
    f = sk if bare else sh
    return (f'<g id="{id}-arm-{side}"><g id="{id}-fore-{side}">{prop}<path d="M{x} 184V262" stroke="{f}" stroke-width="{24 if bare else 28}" stroke-linecap="round"/>{marks}<circle cx="{x}" cy="276" r="15" fill="{sk}"/></g>'
            f'<path d="M{x} 134V184" stroke="{sh}" stroke-width="28" stroke-linecap="round"/></g>')
def _face(id, ex, ey, brow=INK):
    mx, my = ex + 5, ey + 18
    return (f'<g id="{id}-eye"><circle cx="{ex}" cy="{ey}" r="4.4" fill="{INK}"/></g><path id="{id}-brow" d="M{ex-8} {ey-12}H{ex+8}" stroke="{brow}" stroke-width="4" stroke-linecap="round"/>'
            f'<g id="{id}-mc"><path id="{id}-ms" d="M{mx-8} {my-1}q8 7 16 0" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path id="{id}-mw" style="opacity:0" d="M{mx-7} {my+4}q7 -7 14 0" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/></g>'
            f'<g id="{id}-mo" style="opacity:0"><ellipse cx="{mx}" cy="{my+1}" rx="7" ry="6" fill="#5A1F22"/></g>')
RIG = {}
def actor(id, x, h=600, skin=0, shirt="navy", role=None, facing="right", hair="#1B1F2E", bare=False, marks="", floor=915):
    sk, sh = SKINS[skin % 5], SH[shirt]; s = h/470; pants = PANTS if shirt == "navy" else NAVYD; RIG[id] = ("112 64", "100 100")
    flip = 'transform="translate(200,0) scale(-1,1)"' if facing == "left" else ""
    cap = (f'<path d="M60 52Q100 0 140 52Z" fill="{NAVY}"/><rect x="104" y="42" width="62" height="11" rx="5.5" fill="{NAVYD}"/><circle cx="100" cy="26" r="5" fill="{RED}"/>' if role == "driver"
           else f'<path d="M62 66Q66 26 100 26Q136 26 138 60Q130 44 100 44Q72 46 62 66Z" fill="{hair}"/>' if role != "long"
           else f'<path d="M60 112Q50 22 100 24Q146 26 138 60Q126 42 98 46Q82 60 82 112Z" fill="{hair}"/>')
    set_ = f'<path d="M62 70Q60 20 100 20Q140 20 140 60" fill="none" stroke="{INK}" stroke-width="7"/><rect x="54" y="58" width="17" height="28" rx="7" fill="{INK}"/><path d="M62 86Q66 104 108 90" fill="none" stroke="{INK}" stroke-width="4"/>' if role == "dispatcher" else ""
    badge_ = f'<path d="M104 114V152" stroke="{RED}" stroke-width="5"/><rect x="90" y="150" width="28" height="36" rx="4" fill="#fff" stroke="{NAVY}" stroke-width="3"/><rect x="96" y="160" width="16" height="5" fill="{RED}"/>' if role == "manager" else ""
    mark = f'<path d="M78 152l8-14l8 14z" fill="{RED}"/>' if shirt == "navy" else ""
    ph = f'<g id="{id}-ph" style="opacity:0"><rect x="142" y="272" width="20" height="44" rx="5" fill="{INK}"/><rect x="145" y="277" width="14" height="30" rx="2" fill="#8EA0C6"/></g>'
    leg = lambda n, lx: f'<g id="{id}-leg-{n}"><rect x="{lx}" y="292" width="32" height="168" rx="12" fill="{pants}"/><rect x="{lx-5}" y="452" width="44" height="16" rx="8" fill="{INK}"/></g>'
    b = (f'{shadow(100,468,88)}<g {flip}><g id="{id}-all">{leg("l",64)}{leg("r",104)}<g id="{id}-up"><g id="{id}-br">{_arm(id,"l",48,sh,sk,bare)}<rect x="54" y="112" width="92" height="204" rx="26" fill="{sh}"/>{mark}{badge_}'
         f'<rect x="88" y="92" width="24" height="28" fill="{sk}"/><g id="{id}-head"><circle cx="100" cy="66" r="38" fill="{sk}"/>{cap}{set_}{_face(id,112,64,hair)}</g>{_arm(id,"r",152,sh,sk,bare,ph,marks)}</g></g></g></g>')
    return f'<svg id="{id}" class="k" data-fig style="position:absolute;left:{x}px;top:{floor-h}px;overflow:visible" width="{200*s:.0f}" height="{h}" viewBox="0 0 200 470">{b}</svg>'
def rider(id, x, h=510, skin=1, shirt="teal", facing="right", hair="#7A7F8C", floor=915):
    sk, sh = SKINS[skin % 5], SH[shirt]; s = h/400; RIG[id] = ("120 50", "108 84")
    flip = 'transform="translate(260,0) scale(-1,1)"' if facing == "left" else ""
    b = (f'{shadow(130,396,118)}<g {flip}><rect x="38" y="150" width="20" height="150" rx="8" fill="{NAVY}"/><g id="{id}-up"><g id="{id}-br"><rect x="62" y="96" width="96" height="150" rx="28" fill="{sh}"/><rect x="96" y="78" width="22" height="26" fill="{sk}"/>'
         f'<g id="{id}-head"><circle cx="108" cy="52" r="36" fill="{sk}"/><path d="M72 50Q74 14 108 14Q142 14 144 42Q132 28 108 28Q84 30 72 50Z" fill="{hair}"/>{_face(id,120,50,hair)}</g></g></g>'
         f'<rect x="70" y="226" width="120" height="44" rx="18" fill="{NAVYD}"/><rect x="168" y="252" width="34" height="110" rx="14" fill="{NAVYD}"/><rect x="176" y="350" width="56" height="18" rx="8" fill="{INK}"/>'
         f'<g id="{id}-arm"><path d="M134 128L160 208" stroke="{sh}" stroke-width="26" stroke-linecap="round"/><circle cx="168" cy="226" r="14" fill="{sk}"/></g>'
         f'<g id="{id}-wheel"><circle cx="96" cy="322" r="72" fill="none" stroke="{NAVY}" stroke-width="12"/><circle cx="96" cy="322" r="58" fill="none" stroke="{NAVY}" stroke-width="3"/><path d="M96 264V380M38 322H154M55 281L137 363M137 281L55 363" stroke="{NAVY}" stroke-width="4"/><circle cx="96" cy="322" r="9" fill="{NAVY}"/></g><circle cx="214" cy="382" r="13" fill="#fff" stroke="{NAVY}" stroke-width="6"/></g>')
    return f'<svg id="{id}" class="k" data-fig style="position:absolute;left:{x}px;top:{floor-h}px;overflow:visible" width="{260*s:.0f}" height="{h}" viewBox="0 0 260 400">{b}</svg>'
# ---- acting
def alive(id, a, z, seed=0.0):
    """Breathing and blinking for as long as the figure is on screen."""
    loop(f"#{id}-br", a, z, "y:-5", 1.25)
    t = a + .9 + seed
    while t < z - .3: tl(f'tl.to("#{id}-eye",{{scaleY:.1,svgOrigin:"{RIG[id][0]}",duration:.08,yoyo:true,repeat:1}},{t:.2f});'); t += 2.7 + seed*.4
def nod(id, at, deg=7, n=1, d=.3): tl(f'tl.to("#{id}-head",{{rotation:{deg},svgOrigin:"{RIG[id][1]}",duration:{d},ease:"sine.inOut",yoyo:true,repeat:{2*n-1}}},{at:.2f});')
def look(id, at, deg, d=.5): rot(f"#{id}-head", at, deg, RIG[id][1], d)
def lean(id, at, deg, d=.6): rot(f"#{id}-up", at, deg, "100 310" if RIG[id][1] == "100 100" else "110 240", d)
def arm(id, at, up, fore, d=.6, side="r"):
    x = 152 if side == "r" else 48; rot(f"#{id}-arm-{side}", at, up, f"{x} 134", d); rot(f"#{id}-fore-{side}", at, fore, f"{x} 184", d)
def call(id, at): vis(f"#{id}-ph", at + .12, 1); arm(id, at, -48, -160, .65); look(id, at + .3, 4)
def hang_up(id, at): arm(id, at, 0, 0, .55); vis(f"#{id}-ph", at + .5, 0)
def mood(id, at, worry=True):
    vis(f"#{id}-ms", at, int(not worry)); vis(f"#{id}-mw", at, int(worry)); ex, ey = map(int, RIG[id][0].split())
    tl(f'tl.to("#{id}-brow",{{rotation:{-16 if worry else 0},y:{-2 if worry else 0},svgOrigin:"{ex} {ey-12}",duration:.3}},{at:.2f});')
def talk(id, at, d):
    ex, ey = map(int, RIG[id][0].split()); n = int(d / .13) // 2 * 2 - 1
    vis(f"#{id}-mc", at, 0); vis(f"#{id}-mo", at, 1); tl(f'tl.fromTo("#{id}-mo",{{scaleY:1,scaleX:.9}},{{scaleY:.25,scaleX:1.05,svgOrigin:"{ex+5} {ey+19}",duration:.13,ease:"sine.inOut",yoyo:true,repeat:{n},immediateRender:false}},{at:.2f});')
    vis(f"#{id}-mo", at + d, 0); vis(f"#{id}-mc", at + d, 1)
def walk(id, at, dx, d, x0=None, step=.27):
    """Walk dx pixels. Legs and arms swing opposite each other and settle when the figure stops."""
    n = max(1, round(d / step) - 2)
    if x0 is None: tl(f'tl.to("#{id}",{{x:"+={dx}",duration:{d},ease:"sine.inOut"}},{at:.2f});')
    else: tl(f'tl.fromTo("#{id}",{{x:{x0}}},{{x:{x0+dx},duration:{d},ease:"sine.out",immediateRender:false}},{at:.2f});')
    for part, o, s in (("leg-l", "80 306", 1), ("leg-r", "120 306", -1), ("arm-l", "48 134", -.8), ("arm-r", "152 134", .8)):
        e = f"#{id}-{part}"; A = 22 * s
        rot(e, at, A, o, step*.7, "sine.out"); tl(f'tl.to("{e}",{{rotation:{-A:.1f},svgOrigin:"{o}",duration:{step},ease:"sine.inOut",yoyo:true,repeat:{n-1}}},{at+step*.7:.2f});'); rot(e, at + step*.7 + step*n, 0, o, .25)
    tl(f'tl.to("#{id}-all",{{y:-7,duration:{step/2},ease:"sine.inOut",yoyo:true,repeat:{2*n-1}}},{at+.1:.2f});')
def turn(id, at): tl(f'tl.to("#{id}",{{scaleX:"*=-1",duration:.28,ease:"power1.inOut",transformOrigin:"50% 50%"}},{at:.2f});')
# ---- type that moves: words rise out of the line, one after another
css.append(""".w{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .02em .16em;margin:0 -.02em -.16em}.w i{display:inline-block;font-style:normal}
.pt{position:absolute;transform-origin:0 0;font-size:54px;line-height:1.14;font-weight:700;color:#0E1E42}.art{position:absolute}""")
def words(t): return "<br>".join(" ".join(f'<span class="w"><i>{w}</i></span>' for w in l.split()) for l in t.split("|"))
def rise(sel, at, st=.06, d=.55):
    tl(f'tl.set("{sel} .w i",{{yPercent:115}},0);'); tl(f'tl.fromTo("{sel} .w i",{{yPercent:115}},{{yPercent:0,duration:{d},stagger:{st},ease:"power3.out",immediateRender:false}},{at:.2f});')
# ---- live icons, drawn large beside the point being spoken
def live(id, kind, a, z, size=150):
    n, r = NAVY, RED; ln = lambda k, d, c=n, w=9: f'<path id="{id}-{k}" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "phone":
        g = f'<g id="{id}-a"><path d="M42 30q-10 0-10 13q7 38 58 62q14 3 17-7l4-14q0-7-7-10l-17-7q-7 0-10 7q-17-7-24-24q7-3 7-10l-7-17q-3-7-11-7z" transform="translate(-6 16)" fill="{n}"/></g>' + ln("w1", "M92 52q14 6 16 22", r) + ln("w2", "M96 30q30 10 34 42", r)
        loop(f"#{id}-a", a + .4, z, "rotation:9,svgOrigin:'66 84'", .11); loop(f"#{id}-w1", a + .4, z, "opacity:.15", .4); loop(f"#{id}-w2", a + .6, z, "opacity:.15", .4)
    elif kind == "doc":
        g = f'<rect x="28" y="14" width="86" height="116" rx="9" fill="#fff" stroke="{n}" stroke-width="7"/>' + ln("l0", "M46 44H96", r, 8) + ln("l1", "M46 66H96") + ln("l2", "M46 86H96") + ln("l3", "M46 106H78") + f'<g id="{id}-p"><path d="M0 0l8-24l40-40l16 16l-40 40z" fill="{r}"/></g>'
        for k in range(4):
            q = a + .35 + k*.42; tl(f'tl.fromTo("#{id}-l{k}",{{strokeDasharray:"60 60",strokeDashoffset:60}},{{strokeDashoffset:0,duration:.38,ease:"none"}},{q:.2f});')
            tl(f'tl.fromTo("#{id}-p",{{x:46,y:{[44,66,86,106][k]}}},{{x:{[96,96,96,78][k]},duration:.38,ease:"none",immediateRender:{"true" if k == 0 else "false"}}},{q:.2f});')
        tl(f'tl.to("#{id}-p",{{x:104,y:128,duration:.4}},{a+2.1:.2f});')
    elif kind == "alert":
        g = f'<circle id="{id}-r1" cx="75" cy="75" r="44" fill="none" stroke="{r}" stroke-width="5"/><g id="{id}-a"><path d="M75 22L132 122H18Z" fill="{r}" stroke="{r}" stroke-width="14" stroke-linejoin="round"/><path d="M75 58V88" stroke="#fff" stroke-width="12" stroke-linecap="round"/><circle cx="75" cy="108" r="7" fill="#fff"/></g>'
        k = max(1, int((z - a) / 1.3) - 1); tl(f'tl.fromTo("#{id}-r1",{{scale:.8,opacity:.6}},{{scale:1.75,opacity:0,svgOrigin:"75 80",duration:1.3,ease:"power1.out",repeat:{k}}},{a+.3:.2f});'); loop(f"#{id}-a", a + .4, z, "scale:1.06,svgOrigin:'75 90'", .65)
    elif kind == "hand":
        g = f'<g id="{id}-a" transform="translate(-22 -28) scale(2.1)"><path d="M30 66V40Q30 34 35 34Q40 34 40 40V30Q40 24 45 24Q50 24 50 30V32Q50 26 55 26Q60 26 60 32V44Q62 38 66 40Q70 42 68 48L60 64Q56 70 48 70H36Q30 70 30 66Z" fill="{n}"/></g>' + ln("w1", "M22 40L8 28", r) + ln("w2", "M14 70H-4", r) + ln("w3", "M50 14L46-2", r)
        g = f'<g id="{id}-m">{g}</g>'; loop(f"#{id}-m", a + .4, z, "x:9,rotation:5,svgOrigin:'75 110'", .5); loop(f"#{id}-w1, #{id}-w2, #{id}-w3", a + .4, z, "opacity:.1", .5)
    else:
        g = (f'<g id="{id}-b"><circle cx="106" cy="52" r="17" fill="{r}"/><path d="M76 122Q76 76 106 76Q136 76 136 122Z" fill="{r}"/></g><g id="{id}-a"><circle cx="46" cy="66" r="14" fill="{n}"/><path d="M20 122Q20 86 46 86Q72 86 72 122Z" fill="{n}"/></g>')
        tl(f'tl.fromTo("#{id}-b",{{x:46}},{{x:0,duration:1.1,ease:"power2.out"}},{a+.2:.2f});'); loop(f"#{id}-a", a + .5, z, "x:-7", .14)
    return f'<svg id="{id}" class="art" style="left:0;top:0;overflow:visible" width="{size}" height="{size}" viewBox="0 0 150 150">{g}</svg>'
def story(id, rows, times, z, top=404, lines=None, x=TX, big=54, small=34, slot=58):
    """The point being spoken is large with its own moving picture. When the next one starts it shrinks into the list above."""
    o = ""; lines = lines or [1]*len(rows); H = lambda n: 172 + lines[n]*62
    o += f'<div id="{id}-mk" style="position:absolute;left:{x}px;top:{top}px;width:5px;height:100px;background:{RED};transform-origin:0 0"></div>'; hide0(f"#{id}-mk")
    tl(f'tl.fromTo("#{id}-mk",{{opacity:1,scaleY:0}},{{scaleY:{H(0)/100},duration:.5,ease:"power3.out",immediateRender:false}},{times[0]:.2f});')
    for n, ((g, t), at) in enumerate(zip(rows, times)):
        nx = times[n+1] if n + 1 < len(rows) else z; y = top + n*slot
        o += f'<div id="{id}-a{n}" class="art" style="left:{x+36}px;top:{y}px">{live(f"{id}-i{n}", g, at, nx)}</div><div id="{id}-t{n}" class="pt text" data-atom style="left:{x+36}px;top:{y}px;font-size:{big}px">{words(t)}</div>'
        hide0(f"#{id}-a{n}"); tl(f'tl.fromTo("#{id}-a{n}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.6)",transformOrigin:"20% 80%",immediateRender:false}},{at:.2f});')
        tl(f'tl.set("#{id}-t{n}",{{y:172}},0);'); rise(f"#{id}-t{n}", at + .08)
        if n + 1 < len(rows):
            tl(f'tl.to("#{id}-a{n}",{{opacity:0,scale:.4,duration:.3,ease:"power2.in"}},{nx-.35:.2f});'); tl(f'tl.to("#{id}-t{n} .w i",{{yPercent:-115,duration:.28,stagger:.02,ease:"power2.in"}},{nx-.45:.2f});')
            o += f'<div id="{id}-s{n}" class="text" data-atom style="position:absolute;left:{x+36}px;top:{y}px;font-size:{small}px;line-height:44px;font-weight:700;color:{SUB};white-space:nowrap">{words(t.replace("|", " "))}</div>'; rise(f"#{id}-s{n}", nx - .1, .03, .4)
            tl(f'tl.to("#{id}-mk",{{y:{(n+1)*slot},scaleY:{H(n+1)/100},duration:.55,ease:"power3.inOut"}},{nx-.35:.2f});')
    return o
# ---- scenery
def clouds(id, w, a, z, n=3, top=90):
    o = ""
    for i in range(n):
        cx = 80 + i*w/n; o += f'<g id="{id}-c{i}"><g transform="translate({cx:.0f} {top+(i*67)%130}) scale({[1,.7,.85][i%3]})" fill="#fff" opacity=".85"><circle cx="50" cy="40" r="34"/><circle cx="96" cy="28" r="44"/><circle cx="146" cy="42" r="32"/><rect x="24" y="40" width="152" height="34" rx="17"/></g></g>'
        tl(f'tl.fromTo("#{id}-c{i}",{{x:0}},{{x:{70+30*(i%2)},duration:{z-a:.2f},ease:"none",immediateRender:false}},{a:.2f});')
    return o
def tree(id, x, y, s, a, z, i=0):
    loop(f"#{id}", a + .1*(i % 4), z, f"rotation:{2.5 if i%2 else -2.5},svgOrigin:'{x} {y}'", 1.4)
    return f'<g id="{id}"><g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-80" width="12" height="80" fill="#A9BAD6"/><circle cy="-112" r="58" fill="#BCCBE2"/><circle cx="-26" cy="-84" r="34" fill="#C7D4E8"/></g></g>'
def palm(id, x, y, s, a, z, i=0):
    loop(f"#{id}", a + .1*(i % 4), z, f"rotation:{3 if i%2 else -3},svgOrigin:'{x} {y}'", 1.5)
    return (f'<g id="{id}"><g transform="translate({x} {y}) scale({s})"><path d="M-6 0Q4-110 20-200" stroke="#B3C3DC" stroke-width="13" fill="none" stroke-linecap="round"/><g fill="#A9BCD9"><path d="M20-200q-70-50-120 10q70-20 120-10Z"/><path d="M20-200q-50-90-110-70q70 20 110 70Z"/><path d="M20-200q20-90 90-80q-50 20-90 80Z"/><path d="M20-200q80-40 115 25q-60-30-115-25Z"/><path d="M20-200q-60 0-80 70q35-50 80-70Z"/></g></g></g>')
def sky_line(w, y=800): return "".join(f'<path transform="translate({i*1120} {y-800})" d="M0 760h90v-120h110v60h70v-150h96v90h84v-60h120v110h100v-170h90v120h110v-70h100v90h150v100H0Z" fill="{FAR}"/>' for i in range(w//1120 + 1))
def scenery(id, w, a, z, kind="town", ground=800, trees=(), base=1080, cl=3):
    far = sky_line(w, ground) if kind == "town" else "".join(f'<path transform="translate({i*1500} {ground-800})" d="M0 800C150 780 260 560 400 545c60-6 80 30 130 28 70-4 120-90 200-96 130-8 230 220 390 300C1260 800 1400 800 1500 800Z" fill="{FAR}"/>' for i in range(w//1500 + 1))
    sea = "" 
    if kind == "island":
        sea = f'<rect y="{ground-40}" width="{w}" height="60" fill="#C3D6EC"/><g id="{id}-wv">' + "".join(f'<path d="M{60+i*190} {ground-22}q22-12 44 0t44 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>' for i in range(w//190)) + '</g>'; loop(f"#{id}-wv", a, z, "x:34", 1.3)
    t = "".join((palm if kind == "island" else tree)(f"{id}-t{i}", x, ground + 6, s, a, z, i) for i, (x, s) in enumerate(trees))
    return (f'<svg class="fill" style="overflow:visible" width="{w}" height="{base}" viewBox="0 0 {w} {base}">{clouds(id, w, a, z, cl)}<g id="{id}-far">{far}</g>{sea}<rect y="{ground}" width="{w}" height="{base-ground}" fill="{GROUND}"/><rect y="{ground}" width="{w}" height="5" fill="{MID}"/>{t}</svg>')
CURVE = '<svg class="fill" style="z-index:3" width="1180" height="1080" viewBox="0 0 1180 1080"><path d="M1181 0H1096Q1178 540 1060 1080H1181Z" fill="#fff"/></svg>'
def stage(id, body, w=1180):   # -cam is the camera: move or zoom it, never the pieces
    return f'<div class="scene" style="width:{w}px"><div id="{id}-cam" class="fill">{body}</div>{CURVE if w == 1180 else ""}</div>'
def signal(id, x1, y1, x2, y2, at, lift=150, n=3, d=.8, col=None, gap=.22, reps=0):
    """Dots travelling along an arc: a call or a report on its way."""
    col = col or RED; mx, my = (x1+x2)/2, min(y1, y2) - lift; o = f'<path id="{id}-l" d="M{x1} {y1}Q{mx} {my} {x2} {y2}" fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="3 15" stroke-linecap="round" opacity=".55"/>'
    hide0(f"#{id}-l"); tl(f'tl.fromTo("#{id}-l",{{opacity:0}},{{opacity:.55,duration:.3,immediateRender:false}},{at:.2f});')
    for i in range(n):
        o += f'<circle id="{id}-{i}" r="10" fill="{col}" style="opacity:0"/>'; pts = [((1-u)**2*x1+2*u*(1-u)*mx+u*u*x2, (1-u)**2*y1+2*u*(1-u)*my+u*u*y2) for u in (k/12 for k in range(13))]
        kf = ",".join(f"{{x:{p:.0f},y:{q:.0f}}}" for p, q in pts[1:]); s = at + i*gap
        tl(f'tl.set("#{id}-{i}",{{x:{x1},y:{y1}}},0);'); tl(f'tl.fromTo("#{id}-{i}",{{opacity:1,x:{x1},y:{y1}}},{{keyframes:[{kf}],duration:{d},ease:"power1.inOut",repeat:{reps},repeatDelay:{gap},immediateRender:false}},{s:.2f});'); vis(f"#{id}-{i}", s + d*(reps+1) + gap*reps, 0)
    return o
def ring(id, cx, cy, at, n=3, r=60, col=None, d=.9):
    hide0(f"#{id}"); tl(f'tl.fromTo("#{id}",{{opacity:.8,scale:.3}},{{opacity:0,scale:1.5,svgOrigin:"{cx} {cy}",duration:{d},ease:"power1.out",repeat:{n-1},immediateRender:false}},{at:.2f});')
    return f'<circle id="{id}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col or RED}" stroke-width="6"/>'
def over(body, w=1920, h=1080): return f'<svg class="fill" style="overflow:visible" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def tick(id, cx, cy, at, r=40):
    hide0(f"#{id}"); tl(f'tl.fromTo("#{id}",{{opacity:0,scale:.2}},{{opacity:1,scale:1,svgOrigin:"{cx} {cy}",duration:.45,ease:"back.out(2)",immediateRender:false}},{at:.2f});')
    tl(f'tl.fromTo("#{id}-p",{{strokeDashoffset:80}},{{strokeDashoffset:0,duration:.35,ease:"power2.out"}},{at+.2:.2f});')
    return f'<g id="{id}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{kit.GREEN}"/><path id="{id}-p" stroke-dasharray="80" d="M{cx-r*.42} {cy+r*.02}l{r*.3} {r*.32}l{r*.52}-{r*.6}" fill="none" stroke="#fff" stroke-width="{r*.2}" stroke-linecap="round" stroke-linejoin="round"/></g>'
def office(id, x, w, label, at, floor, kind="plain", z=0, rows=3, lit=None):
    """Agency building: grows out of the ground, then its windows light up when the report arrives."""
    s = w/420; H = 130 + rows*86; win = ""
    for i in range(rows*4):
        r, c = divmod(i, 4)
        win += f'<rect id="{id}-n{i}" x="{52+c*90}" y="{54+r*86}" width="56" height="56" rx="6" fill="{NAVY}"/>'
        if lit: tl(f'tl.to("#{id}-n{i}",{{fill:"#F2D48A",duration:.2}},{lit+((i*5)%(rows*4))*.07:.2f});')
    top = {"plain": "", "flag": f'<path d="M210 0V-96" stroke="{NAVY}" stroke-width="8"/><path id="{id}-fl" d="M214-94Q250-110 286-94T340-94V-46Q310-32 286-46T214-46Z" fill="{RED}"/>',
           "heart": f'<circle cx="210" cy="-14" r="46" fill="#fff" stroke="{NAVY}" stroke-width="5"/><g id="{id}-fl"><path d="M210 12Q178-12 180-28Q184-42 196-42Q206-40 210-30Q214-40 224-42Q236-42 240-28Q242-12 210 12Z" fill="{RED}"/></g>'}[kind]
    if kind == "flag": loop(f"#{id}-fl", at + .4, z, "skewY:5,scaleX:.93,svgOrigin:'214 -70'", .45)
    if kind == "heart": loop(f"#{id}-fl", at + .4, z, "scale:1.16,svgOrigin:'210 -14'", .45)
    sw = max(190, len(label)*19 + 44)
    b = (f'<g id="{id}-g">{top}<rect x="16" y="20" width="388" height="{H-20}" fill="#fff" stroke="{NAVY}" stroke-width="4"/><rect width="420" height="26" rx="4" fill="{NAVY}"/>{win}<rect x="164" y="{H-72}" width="92" height="72" fill="{NAVYD}"/><path d="M210 {H-72}V{H}" stroke="{GREY}" stroke-width="3"/>'
         f'<rect x="{210-sw/2}" y="{H-124}" width="{sw}" height="50" rx="10" fill="#fff" stroke="{NAVY}" stroke-width="4"/><text x="210" y="{H-89}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="28" fill="{INK}" letter-spacing="1">{label}</text></g>')
    hide0(f"#{id}"); tl(f'tl.set("#{id}",{{opacity:1}},{at:.2f});'); tl(f'tl.fromTo("#{id}-g",{{scaleY:0}},{{scaleY:1,svgOrigin:"210 {H}",duration:.75,ease:"back.out(1.3)",immediateRender:false}},{at:.2f});')
    return f'<svg id="{id}" class="k" data-fig style="position:absolute;left:{x}px;top:{floor-H*s:.0f}px;overflow:visible" width="{w}" height="{H*s:.0f}" viewBox="0 0 420 {H}"><ellipse cx="210" cy="{H}" rx="225" ry="12" fill="#14285A" opacity=".09"/>{b}</svg>'
# ======== layouts: every scene is one SHOT holding one of these
def kicker(text, x=TX, col=RED): return f'<div class="kick text" data-atom style="left:{x}px;color:{col}">{text}</div>'
def logo(right=88): return f'<img class="logo" style="right:{right}px" src="assets/aw-logo.png">'
def heading(id, text, at, top=196, x=TX, w=TW, size=72):
    """Serif heading whose words rise in. Use | for a line break."""
    rise(f"#{id}", at, .09); return f'<div id="{id}" class="head text" data-atom style="left:{x}px;top:{top}px;width:{w}px;font-size:{size}px">{words(text)}</div>'
def SHOT(id, a, z, body):
    """One full-screen shot from a to z. It wipes in from the right, so two sets of text are never on top of each other."""
    html.append(f'<div id="{id}" class="layer">{body}</div>'); s = max(a - .3, 0)
    tl(f'tl.set("#{id}",{{opacity:1}},{s:.2f});')
    if a > .01: tl(f'tl.fromTo("#{id}",{{clipPath:"inset(0% 0% 0% 100%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:.6,ease:"power3.inOut",immediateRender:false}},{s:.2f});')
    tl(f'tl.set("#{id}",{{opacity:0}},{z + .4:.2f});')
def cam(id, at, props, d=1.0, ease="power2.inOut"): tl(f'tl.to("#{id}-cam",{{{props},duration:{d},ease:"{ease}"}},{at:.2f});')
def drive(id, at, x, dist, d, ease="power2.inOut"):
    """Van drives to x (offset from where it was placed). Wheels turn to match the distance."""
    tl(f'tl.to("#{id}",{{x:{x},duration:{d},ease:"{ease}"}},{at:.2f});')
    for n, cx in ((1, 140), (2, 496)): tl(f'tl.to("#{id}-wheel{n}",{{rotation:"+={round(dist/3.4)}",svgOrigin:"{cx} 252",duration:{d},ease:"{ease}"}},{at:.2f});')
def road(w, y=872): return over(f'<rect y="{y}" width="{w}" height="78" fill="#BFCCE0"/>' + "".join(f'<rect x="{i*120}" y="{y+36}" width="62" height="6" rx="3" fill="#fff"/>' for i in range(w//120)), w)
def MODULE_CARD(id, kick, title_html, sub, a, z):
    """Title and module card: the heartbeat line is the road and the van drives it. <br> marks line breaks in the title."""
    t = title_html.replace("<br>", "|"); n = t.count("|") + 1; size = {1: 104, 2: 96}.get(n, 80); lh = 1.04; y0 = 250 if n < 3 else 200; y1 = y0 + 60; y2 = y1 + n*size*lh + 56
    long = max(len(x) for x in t.split("|")); size = min(size, int(1000/(long*.44)))
    beat = "M0 40H150l16-34 20 62 16-28H420l14-24 12 40 12-16H1040"; q = a + (.1 if a > .01 else 0); d = min(3.6, z - a - .5)
    SHOT(id, a, z, f'''<svg class="fill" width="1920" height="1080" viewBox="0 0 1920 1080"><g id="{id}-s"><path d="M-400 0H1250L1096 1080H-400Z" fill="{NAVY}"/><path d="M1250 0h16L1112 1080h-16Z" fill="{RED}"/></g>
<g transform="translate(0 850)" fill="none" stroke-width="4" stroke-linejoin="round"><path id="{id}-b" d="{beat}" stroke="{SALMON}" pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100"/></g></svg>{van(id + "-v", -330, 748, 300)}
<div id="{id}-k" class="text" data-atom style="position:absolute;left:112px;top:{y0}px;font-size:26px;font-weight:700;letter-spacing:.2em;color:{SALMON};white-space:nowrap">{kick}</div>
<div id="{id}-t" class="text" data-atom style="position:absolute;left:112px;top:{y1}px;font-family:'EB Garamond';font-weight:500;font-size:{size}px;line-height:{lh};color:#fff;white-space:nowrap">{words(t)}</div>
<div id="{id}-u" class="text" data-atom style="position:absolute;left:112px;top:{y2:.0f}px;width:860px;font-size:30px;line-height:1.5;color:#C9D4EA">{words(sub)}</div>
<img id="{id}-l" src="assets/aw-logo.png" style="position:absolute;left:1312px;top:424px;width:480px">''')
    if a < .01: tl(f'tl.fromTo("#{id}-s",{{x:-1300}},{{x:0,duration:.9,ease:"power3.out"}},0);')
    fade(f"#{id}-k", q + .4, .4, x=-14); rise(f"#{id}-t", q + .5, .09, .7); rise(f"#{id}-u", q + 1.0, .04)
    tl(f'tl.fromTo("#{id}-l",{{opacity:0,scale:.86}},{{opacity:1,scale:1,duration:.8,ease:"power3.out"}},{q+.35:.2f});'); tl(f'tl.fromTo("#{id}-b",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{d-.2:.2f},ease:"sine.inOut"}},{q+.5:.2f});')
    drive(id + "-v", q + .5, 1060, 1060, round(d, 2), "sine.inOut"); loop(f"#{id}-l", q + 1.3, z, "scale:1.025", 1.1)
def CONVERSATION(id, a, z, kick, pairs, left="PASSENGER", right="DRIVER", kind="town", worried=True):
    """Two lines at a time. The camera moves to whoever is speaking and the words arrive at speaking pace.
    pairs = [(what the person on the left says, what the person on the right says), ...]"""
    L_, R_ = f"{id}-p", f"{id}-d"; tot = sum(len((p + " " + d).split()) for p, d in pairs)
    arcs = "".join(f'<path id="{id}-{w}{i}" d="M{x+s*i*22} {y-20-i*10}q{s*(12+i*6)} {20+i*10} 0 {40+i*20}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" style="opacity:0"/>' for w, x, y, s, c in (("l", 372, 490, 1, NAVY), ("r", 660, 422, -1, RED)) for i in range(3))
    body = scenery(id, 1300, a, z, kind, 820, [(40, 1.2), (1010, 1.0), (1150, 1.3)]) + van(id + "-v", 250, 545, 660) + rider(L_, 90, skin=1, shirt="teal") + actor(R_, 640, skin=3, role="driver", facing="left") + over(arcs)
    alive(L_, a, z, .2); alive(R_, a, z, .9)
    if worried: mood(L_, a)
    panel = f'<div style="position:absolute;left:{TX}px;top:500px;width:{TW}px;height:2px;background:{HAIR}"></div>'; t = a + .4; avail = z - a - .6
    def speak(who, w, at, d):
        talk(who, at, d)
        for i in range(3):
            for k in range(max(1, int((d - .5)/.62))): tl(f'tl.to("#{id}-{w}{i}",{{opacity:.9,duration:.22,yoyo:true,repeat:1}},{at+i*.12+k*.62:.2f});')
    for n, (p, d) in enumerate(pairs):
        np, nd = len(p.split()), len(d.split()); ln = avail * (np + nd + 8) / (tot + 8*len(pairs)); half = ln * (np + 4) / (np + nd + 8); st = min(.2, half*.55/max(np, 1), (ln - half)*.5/max(nd, 1))
        panel += f'<div id="{id}-{n}a" class="say text" data-atom style="top:200px"><b>{left}</b><span>{words(p)}</span></div><div id="{id}-{n}b" class="say text" data-atom style="top:540px"><b style="color:{RED}">{right}</b><span>{words(d)}</span></div>'
        for s in "ab": hide0(f"#{id}-{n}{s}")
        vis(f"#{id}-{n}a", t, 1); rise(f"#{id}-{n}a", t, st, .45); speak(L_, "l", t + .1, np*st + .3); look(L_, t + .3, 10, .6); cam(id, t - .3, "scale:1.24,x:0" + (",transformOrigin:'200px 720px'" if n == 0 else ""), 1.1)
        vis(f"#{id}-{n}b", t + half, 1); rise(f"#{id}-{n}b", t + half, st, .45); speak(R_, "r", t + half + .1, nd*st + .3); to(f"#{id}-{n}a", t + half, "opacity:.74", .4); cam(id, t + half - .35, "x:-110,scale:1.16", 1.0)
        look(L_, t + half + .4, -4, .5); arm(R_, t + half + .2, -46, -50, .5); arm(R_, t + ln - .7, 0, 0, .5); t += ln
        if n < len(pairs) - 1: out(f"#{id}-{n}a, #{id}-{n}b", t - .3, .25)
    SHOT(id, a, z, stage(id, body) + kicker(kick) + logo() + panel)
def _pic(id, k, lit, e, z):
    box = lambda g: f'<svg id="{id}" class="art" style="left:0;top:0;overflow:visible" width="92" height="92" viewBox="0 0 150 150">{g}</svg>'
    if k == "agency":
        for i in range(4): tl(f'tl.fromTo("#{id}-{i}",{{scaleY:.1}},{{scaleY:1,svgOrigin:"75 120",duration:.45,ease:"back.out(1.6)",immediateRender:false}},{lit+i*.14:.2f});')
        return box(f'<path d="M12 56L75 16L138 56Z" fill="{NAVY}"/><path d="M8 132H142" stroke="{NAVY}" stroke-width="14" stroke-linecap="round"/>' + "".join(f'<rect id="{id}-{i}" x="{26+i*30}" y="66" width="15" height="54" fill="{RED}"/>' for i in range(4)))
    if k == "form":
        for i in range(3): tl(f'tl.fromTo("#{id}-{i}",{{strokeDashoffset:90}},{{strokeDashoffset:0,duration:.4,ease:"none",immediateRender:false}},{lit+i*.35:.2f});')
        return box(f'<rect x="8" y="22" width="134" height="88" rx="9" fill="#fff" stroke="{NAVY}" stroke-width="9"/><path d="M75 110V134M46 136H104" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>' + "".join(f'<path id="{id}-{i}" d="M30 {46+i*22}H{[118,96,108][i]}" stroke="{[RED,NAVY,NAVY][i]}" stroke-width="9" stroke-linecap="round" stroke-dasharray="90"/>' for i in range(3)))
    if k == "siren":
        loop(f"#{id}-b", lit, z, "opacity:.1", .3)
        return box(f'<g id="{id}-b" stroke="{RED}" stroke-width="9" stroke-linecap="round"><path d="M75 26V4M34 40L18 24M116 40L132 24M22 78H2M128 78H148"/></g><path d="M36 118V86Q36 48 75 48Q114 48 114 86V118Z" fill="{RED}"/><rect x="22" y="116" width="106" height="20" rx="6" fill="{NAVY}"/><path d="M56 88Q56 68 74 66" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>')
    return live(id, k, lit - .1, e, 92)
def REFERENCE(id, a, z, title, rows, cite, kick="ON-SCREEN REFERENCE"):
    """Full-screen reference table, 2 to 5 rows of (picture, label, value). Pictures: phone, agency, doc, form, siren, alert, hand, users.
    A highlight visits each row in turn. A "siren" row is red and larger: keep it for 911."""
    n_ = len(rows); H = min(146, 730/n_); top = 176 + (730 - H*n_)/2; r0 = a + .5; S = max(.6, (z - a - 2.2)/n_)
    body = (f'<div style="position:absolute;left:0;top:0;width:620px;height:1080px;background:{NAVY};overflow:hidden"><svg class="fill" width="620" height="1080" viewBox="0 0 620 1080"><g id="{id}-w" stroke="#3E568F" stroke-width="4" fill="none" stroke-linecap="round">' + "".join(f'<path d="M{-80+(r%2)*60} {600+r*46}' + "q30-18 60 0t60 0"*7 + '"/>' for r in range(5)) + '</g></svg></div>'
            f'<div style="position:absolute;left:620px;top:0;width:8px;height:1080px;background:{RED}"></div><div class="text" data-atom style="position:absolute;left:96px;top:176px;font-size:22px;font-weight:700;letter-spacing:.14em;color:{SALMON}">{kick}</div>'
            f'<div id="{id}-t" class="text" data-atom style="position:absolute;left:96px;top:222px;width:480px;font-family:\'EB Garamond\';font-weight:500;font-size:{84 if title.count("|") < 3 else 72}px;line-height:1.04;color:#fff">{words(title)}</div><div class="text" data-atom style="position:absolute;left:96px;top:866px;width:480px;font-size:24px;line-height:1.4;color:#C9D4EA">{cite.replace("|", "<br>")}</div>{logo(96)}'
            f'<div id="{id}-hl" style="position:absolute;left:676px;top:{top:.0f}px;width:1180px;height:{H:.0f}px;background:{SOFT};border-left:6px solid {RED}"></div>')
    loop(f"#{id}-w", a, z, "x:46", 1.8); rise(f"#{id}-t", a + .1, .1); fade(f"#{id}-hl", r0, .4)
    for n, (k, l, v) in enumerate(rows):
        lit = r0 + n*S; hot = k == "siren"; size = 56 if hot else min(38, int(690/(len(v)*.56)))
        body += (f'<div id="{id}-r{n}" style="position:absolute;left:724px;top:{top+n*H:.0f}px;width:1100px;height:{H:.0f}px"><div style="position:absolute;left:0;top:{(H-92)/2:.0f}px;width:92px;height:92px">{_pic(f"{id}-g{n}", k, lit, min(lit + S + .1, z), z)}</div>'
                 f'<div class="text" data-atom style="position:absolute;left:136px;top:0;height:{H:.0f}px;width:270px;display:flex;align-items:center;font-size:28px;color:{SUB}">{l}</div><div id="{id}-v{n}" class="text" data-atom style="position:absolute;left:420px;top:0;height:{H:.0f}px;display:flex;align-items:center;font-size:{size}px;font-weight:700;color:{RED if hot else INK};white-space:nowrap"><span>{words(v)}</span></div></div>')
        fade(f"#{id}-r{n}", r0 + n*.28, .4, x=-20); rise(f"#{id}-v{n}", r0 + n*.28 + .1, .05)
        if n: tl(f'tl.to("#{id}-hl",{{y:{n*H:.0f},duration:.5,ease:"power3.inOut"}},{lit-.3:.2f});')
    SHOT(id, a, z, body)
