# Shared scene helpers (executed inside build.py's namespace).
import re as _re
if not globals().get("_COMMON_CSS"):
    _COMMON_CSS = True
    css.append(f""".term{{position:absolute;left:0;right:0;text-align:center;font-family:"EB Garamond";font-weight:500;color:{NAVY}}}
.pill{{position:absolute;background:#fff;border:3px solid {NAVY};border-radius:40px;padding:14px 30px;font-size:34px;font-weight:700;color:{INK};white-space:nowrap;box-shadow:0 10px 24px rgba(20,40,90,.08)}}
.pill.red{{border-color:{RED}}} .pill.green{{border-color:{GREEN}}}""")
def world(k, sfx, items, a, z, floor=True):
    fl = '<div class="floor"></div>' if floor else ''
    html.append(f'<div id="{k}-{sfx}" class="layer">{fl}{"".join(items)}</div>')
    show(f"#{k}-{sfx}", a - 0.4, 0.5); fadeout(f"#{k}-{sfx}", z - 0.5)
    # slow camera push for the life of the frame, so a long sentence never sits on a frozen picture
    tl(f'tl.fromTo("#{k}-{sfx}",{{scale:1}},{{scale:1.035,duration:{max(z - a + 0.4, 1):.2f},ease:"none",transformOrigin:"50% 55%",immediateRender:false}},{a - 0.4:.2f});')
def term(id, text, y=150, size=72): return f'<div id="{id}" class="term op0" style="top:{y}px;font-size:{size}px">{text}</div>'
def pill(id, x, y, text, red=False, cls=""): return f'<div id="{id}" class="pill op0{" red" if red else ""} {cls}" style="left:{x}px;top:{y}px">{text}</div>'
def pillc(id, cx, y, text, w=None, red=False, cls=""):
    w = w or int(len(text) * 19 + 70)
    return f'<div id="{id}" class="pill op0{" red" if red else ""} {cls}" style="left:{cx-w/2:.0f}px;top:{y}px;width:{w}px;text-align:center;box-sizing:border-box">{text}</div>'
def dim(sel, at): tl(f'tl.to("{sel}",{{opacity:.28,duration:.4}},{at:.2f});')
def lit(sel, at): tl(f'tl.to("{sel}",{{opacity:1,duration:.4}},{at:.2f});')
_SS = {s_[0]: s_[2] for s_ in SCENES}
def L(k, i): return real.get(f"{k}_{i:02d}", est(_SS[k][i]))   # real narration length when audio exists
def T(k, i, off=0.0):
    """time inside sentence i: off>=0 seconds after start; -1<off<0 -> fraction of the sentence (e.g. -0.5 = halfway)."""
    return C(k, i) + (L(k, i) * -off if -1 < off < 0 else off)
def F(k, sfx, i0, i1, els, floor=True):
    """One frame of a scene, on screen from sentence i0 to sentence i1 (None = scene end).
    els: (html, i, off, anim) with anim fade|pop|rise|none, or ops ('dim'|'lit'|'hide', sel, i, off), ('to', sel, i, off, props, dur)."""
    a = (win[k][0] + 0.4) if i0 == 0 else C(k, i0)
    z = C(k, i1) if i1 is not None else win[k][1]
    if z - a < 2.0: print(f"SHORT FRAME {k}-{sfx} {a:.2f}-{z:.2f} ({z-a:.2f}s)")
    items = []
    for e in els:
        if e[0] in ("dim", "lit", "hide", "to", "drive", "anim"): continue
        items.append(e[0])
    world(k, sfx, items, a, z, floor)
    for e in els:
        if e[0] == "anim":
            sel_ = e[1] if e[1].startswith("#") else "#" + _re.search(r'id="([^"]+)"', e[1]).group(1)
            fadein(sel_, T(k, e[2], e[3]), 0.45, 12); continue
        if e[0] == "dim": dim(e[1], T(k, e[2], e[3])); continue
        if e[0] == "lit": lit(e[1], T(k, e[2], e[3])); continue
        if e[0] == "hide": tl(f'tl.to("{e[1]}",{{opacity:0,duration:.4}},{T(k,e[2],e[3]):.2f});'); continue
        if e[0] == "to": tl(f'tl.to("{e[1]}",{{{e[4]},duration:{e[5] if len(e)>5 else 1.2},ease:"power2.inOut"}},{T(k,e[2],e[3]):.2f});'); continue
        if e[0] == "drive": tl(f'tl.fromTo("{e[1]}",{{x:-760}},{{x:0,duration:2,ease:"power2.out",immediateRender:false}},{T(k,e[2],e[3]):.2f});'); continue
        h, i, off, anim = e
        if anim == "none": continue
        sel = "#" + _re.search(r'id="([^"]+)"', h).group(1)
        at = T(k, i, off)
        if anim == "pop": pop(sel, at)
        elif anim == "rise": fadein(sel, at, 0.5, 30)
        else: fadein(sel, at, 0.45, 12)
def row(prefix, cx_list, y, kinds, size=130, fn="badge"):
    out = []
    for n, (cx, kd) in enumerate(zip(cx_list, kinds)):
        f = badge if fn == "badge" and kd in ("check","x","alert","phone","eye","chat") else icon
        out.append(f(f"{prefix}{n}", cx - size/2, y, kd, size))
    return out

if not globals().get("_COMMON_CSS2"):
    _COMMON_CSS2 = True
    css.append(f""".rc{{position:absolute;left:300px;width:1320px;top:150px;background:#fff;border-radius:24px;border:3px solid {NAVY};box-shadow:0 20px 50px rgba(20,40,90,.12);overflow:hidden}}
.rc .hd{{background:{NAVY};color:#fff;padding:22px 40px;font-family:"EB Garamond";font-weight:500;font-size:46px}}
.rc .hd small{{display:block;font-family:Inter;font-size:20px;font-weight:700;letter-spacing:.2em;color:#E8837F;margin-bottom:4px}}
.rc .r{{display:flex;padding:16px 40px;border-top:2px solid {LINE};font-size:31px;align-items:center}}
.rc .r b{{width:480px;color:{MUTED};font-weight:600;flex:none}} .rc .r span{{color:{INK};font-weight:700}}
.rc .ct{{padding:14px 40px 18px;font-size:21px;color:{MUTED};border-top:2px solid {LINE};background:{TINT}}}
.dl{{position:absolute;left:260px;width:1400px;top:140px}}
.dl .m{{position:absolute;max-width:1000px;padding:18px 28px;border-radius:22px;font-size:30px;line-height:1.3;box-shadow:0 8px 20px rgba(20,40,90,.08)}}
.dl .m i{{display:block;font-style:normal;font-size:18px;font-weight:700;letter-spacing:.14em;margin-bottom:4px}}
.dl .a{{left:0;background:#fff;border:3px solid {NAVY};color:{INK}}} .dl .a i{{color:{MUTED}}}
.dl .b{{right:0;background:{NAVY};color:#fff;text-align:left}} .dl .b i{{color:#E8837F}}""")
def refcard(id, kicker, title, rows, cite, lw=480):
    rs = "".join(f'<div id="{id}-r{n}" class="r op0"><b style="width:{lw}px">{a_}</b><span>{b_}</span></div>' for n, (a_, b_) in enumerate(rows))
    ct = f'<div id="{id}-ct" class="ct op0">{cite}</div>' if cite else f'<i id="{id}-ct"></i>'
    return f'<div id="{id}" class="rc op0"><div class="hd"><small>{kicker}</small>{title}</div>{rs}{ct}</div>', len(rows)
def REF(k, sfx, i, kicker, title, rows, cite, lw=480):
    """reference-card frame for hold sentence i"""
    h, n = refcard(f"{k}-{sfx}c", kicker, title, rows, cite, lw)
    els = [(h, i, 0.2, "fade")] + [(f'<i id="{k}-{sfx}c-r{j}"></i>', i, 0.8 + j*0.45, "fade") for j in range(n)] + [(f'<i id="{k}-{sfx}c-ct"></i>', i, 0.8 + n*0.45, "fade")]
    # the <i> placeholders only carry ids for animation; the real nodes live inside the card
    F(k, sfx, i, i + 1 if i + 1 < len(_SS[k]) else None, [els[0]] + [("anim", e[0], e[1], e[2]) for e in els[1:]], floor=False)
def DIALOG(k, sfx, i, lines, size=30, maxw=1000):
    """on-screen conversation for hold sentence i; lines = [(speaker, text, side 'a'|'b')]"""
    def layout(sz, mw):
        cpl = mw / (sz * 0.53); y = 0; out = []
        for n, (who, txt, side) in enumerate(lines):
            nl = int(len(txt) / cpl) + 1
            out.append((n, who, txt, side, y)); y += 40 + sz*0.9 + nl * sz * 1.32 + 16
        return out, y
    lay, hgt = layout(size, maxw)
    while hgt > 700 and size > 22:
        size -= 1; maxw = min(1300, maxw + 30); lay, hgt = layout(size, maxw)
    ms = [f'<div id="{k}-{sfx}m{n}" class="m {side} op0" style="top:{y:.0f}px;font-size:{size}px;max-width:{maxw}px"><i>{who.upper()}</i>{txt}</div>' for n, who, txt, side, y in lay]
    hold = L(k, i); per = (hold - 1.5) / len(lines)
    F(k, sfx, i, i + 1 if i + 1 < len(_SS[k]) else None,
      [(f'<div id="{k}-{sfx}d" class="dl" style="top:{130 + max(0, (700-hgt)/2):.0f}px">{"".join(ms)}</div>', i, 0, "none")] + [("anim", f"#{k}-{sfx}m{n}", i, 0.4 + n*per) for n in range(len(lines))], floor=False)
