# America West flat illustration kit (rebuilt from the approved HIPAA brief).
NAVY="#1F3568"; NAVYD="#14285A"; RED="#B31F23"; INK="#0E1E42"; MUTED="#5A6B85"
LINE="#E3E8F1"; TINT="#EAEFF8"; GREEN="#1E8A50"; BG="#F2F5FA"; PANTS="#5B6E93"; GREY="#8E9DBB"
SKINS=["#8D5A3B","#C68B5E","#E8B48E","#5E3A24","#B97A4E"]
O=f'stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"'

def _svg(id, w, h, vb, body, x, y, extra=""):
    return (f'<svg id="{id}" class="k" style="position:absolute;left:{x}px;top:{y}px;overflow:visible{extra}" '
            f'width="{w}" height="{h}" viewBox="{vb}">{body}</svg>')

def shadow(cx, cy, rx):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*0.12:.0f}" fill="#14285A" opacity=".09"/>'

def person(id, x, y, h=470, skin=0, shirt="navy", role=None, facing="right", hair="#1B1F2E"):
    """Standing figure. Feet at (x+100*s, y+h). Ids: -arm-l, -arm-r, -head."""
    s = h/470; sk = SKINS[skin % len(SKINS)]
    sh = {"navy":NAVY,"grey":"#8C9CBC","red":RED,"green":"#3E7D5E","light":"#B9C4DA","teal":"#3F7A86"}[shirt]
    pants = NAVYD if shirt != "navy" else PANTS
    flip = 'transform="translate(200,0) scale(-1,1)"' if facing == "left" else ""
    hat = ""
    if role == "driver":
        hat = (f'<path d="M60 52 Q100 0 140 52 Z" fill="{NAVY}"/><rect x="104" y="44" width="62" height="12" rx="6" fill="{NAVYD}"/>'
               f'<circle cx="100" cy="26" r="5" fill="{RED}"/>')
    else:
        hat = f'<path d="M62 66 Q66 26 100 26 Q136 26 138 66 Q130 46 100 46 Q72 46 62 66Z" fill="{hair}"/>'
    prop = ""
    if role == "dispatcher":
        prop = (f'<path d="M60 70 Q60 22 100 22 Q140 22 140 70" fill="none" stroke="{INK}" stroke-width="7"/>'
                f'<rect x="52" y="64" width="16" height="26" rx="6" fill="{INK}"/><path d="M60 90 Q66 118 92 116" fill="none" stroke="{INK}" stroke-width="4"/>')
    if role == "manager":
        prop = f'<rect x="108" y="150" width="26" height="34" rx="4" fill="#fff" {O}/><rect x="114" y="158" width="14" height="4" fill="{RED}"/>'
    front = ""
    if role == "supervisor":
        front = f'<rect x="96" y="176" width="56" height="74" rx="6" fill="#fff" {O}/><rect x="110" y="170" width="28" height="12" rx="3" fill="{NAVYD}"/><rect x="106" y="196" width="36" height="5" fill="{LINE}"/><rect x="106" y="210" width="36" height="5" fill="{LINE}"/>'
    mark = f'<path d="M78 150 l8 -14 l8 14z" fill="{RED}"/>' if shirt == "navy" else ""
    body = (f'<g {flip}>{shadow(100,468,95)}'
            f'<rect x="64" y="300" width="32" height="160" rx="12" fill="{pants}"/><rect x="104" y="300" width="32" height="160" rx="12" fill="{pants}"/>'
            f'<rect x="58" y="452" width="42" height="16" rx="8" fill="{NAVYD}"/><rect x="100" y="452" width="44" height="16" rx="8" fill="{NAVYD}"/>'
            f'<g id="{id}-arm-l"><rect x="34" y="120" width="28" height="160" rx="14" fill="{sh}"/><circle cx="48" cy="284" r="15" fill="{sk}"/></g>'
            f'<rect x="54" y="112" width="92" height="200" rx="26" fill="{sh}"/>{mark}'
            f'<rect x="88" y="96" width="24" height="24" fill="{sk}"/>'
            f'<g id="{id}-head"><circle cx="100" cy="66" r="38" fill="{sk}"/><circle cx="112" cy="64" r="4" fill="{INK}"/>{hat}</g>{prop}'
            f'<g id="{id}-arm-r"><rect x="138" y="120" width="28" height="160" rx="14" fill="{sh}"/><circle cx="152" cy="284" r="15" fill="{sk}"/></g>{front}</g>')
    return _svg(id, 200*s, h, "0 0 200 470", body, x, y)

def wheelchair_person(id, x, y, h=400, skin=1, shirt="light", facing="right", hair="#7A7F8C"):
    s = h/400; sk = SKINS[skin % len(SKINS)]
    sh = {"light":"#9AA8C4","grey":"#8C9CBC","teal":"#3F7A86","green":"#3E7D5E"}[shirt]
    flip = 'transform="translate(260,0) scale(-1,1)"' if facing == "left" else ""
    body = (f'<g {flip}>{shadow(130,396,120)}'
            f'<rect x="38" y="150" width="20" height="150" rx="8" fill="{NAVY}"/>'
            
            f'<rect x="62" y="96" width="96" height="150" rx="28" fill="{sh}"/>'
            f'<rect x="70" y="226" width="120" height="44" rx="18" fill="{NAVYD}"/>'
            f'<rect x="168" y="252" width="34" height="110" rx="14" fill="{NAVYD}"/><rect x="176" y="350" width="56" height="18" rx="8" fill="{INK}"/>'
            f'<g id="{id}-arm"><rect x="128" y="120" width="26" height="110" rx="13" fill="{sh}" transform="rotate(-18 141 125)"/><circle cx="172" cy="226" r="14" fill="{sk}"/></g>'
            f'<rect x="96" y="80" width="22" height="22" fill="{sk}"/>'
            f'<g id="{id}-head"><circle cx="108" cy="52" r="36" fill="{sk}"/><circle cx="120" cy="50" r="4" fill="{INK}"/>'
            f'<path d="M72 50 Q74 14 108 14 Q142 14 144 46 Q132 30 108 30 Q84 30 72 50Z" fill="{hair}"/></g>'
            f'<g id="{id}-wheel"><circle cx="96" cy="322" r="72" fill="none" stroke="{NAVY}" stroke-width="12"/><circle cx="96" cy="322" r="58" fill="none" stroke="{NAVY}" stroke-width="3"/>'
            f'<path d="M96 264 V380 M38 322 H154 M55 281 L137 363 M137 281 L55 363" stroke="{NAVY}" stroke-width="4"/><circle cx="96" cy="322" r="9" fill="{NAVY}"/></g>'
            f'<circle cx="214" cy="382" r="13" fill="#fff" stroke="{NAVY}" stroke-width="6"/></g>')
    return _svg(id, 260*s, h, "0 0 260 400", body, x, y)

def van(id, x, y, w=640, facing="right"):
    s = w/640
    flip = 'transform="translate(640,0) scale(-1,1)"' if facing == "left" else ""
    wheel = lambda i, cx: (f'<g id="{id}-wheel{i}"><circle cx="{cx}" cy="252" r="46" fill="{INK}"/><circle cx="{cx}" cy="252" r="22" fill="#fff"/>'
                           f'<path d="M{cx-22} 252 H{cx+22} M{cx} 230 V274" stroke="{GREY}" stroke-width="4"/><circle cx="{cx}" cy="252" r="7" fill="{NAVY}"/></g>')
    body = (f'<g {flip}>{shadow(320,292,330)}'
            f'<path d="M30 70 Q30 24 80 24 H430 Q470 24 500 60 L560 120 Q610 130 616 170 V236 Q616 252 600 252 H30 Q16 252 16 236 V90 Q16 70 30 70Z" fill="#fff" {O}/>'
            f'<rect x="40" y="44" width="96" height="70" rx="12" fill="{NAVY}"/><rect x="152" y="44" width="136" height="70" rx="12" fill="{NAVY}"/>'
            f'<path d="M304 44 H430 Q452 44 470 64 L514 114 H304Z" fill="{NAVY}"/>'
            f'<rect x="52" y="54" width="10" height="44" rx="5" fill="#8EA0C6"/><rect x="166" y="54" width="10" height="44" rx="5" fill="#8EA0C6"/>'
            f'<rect x="16" y="150" width="600" height="16" fill="{RED}"/><rect x="16" y="170" width="600" height="6" fill="{NAVY}"/>'
            f'<path d="M144 30 V250 M296 30 V250" stroke="{NAVY}" stroke-width="3"/>'
            f'<rect x="214" y="128" width="40" height="8" rx="4" fill="{NAVY}"/><rect x="360" y="128" width="40" height="8" rx="4" fill="{NAVY}"/>'
            f'<rect x="596" y="150" width="22" height="30" rx="6" fill="#F2D48A" {O}/><rect x="4" y="214" width="36" height="20" rx="8" fill="#C9D2E4" {O}/>'
            f'<rect x="598" y="214" width="34" height="20" rx="8" fill="#C9D2E4" {O}/>'
            f'<g transform="translate(60 196) scale(.8)" fill="none" stroke="{NAVY}" stroke-width="5"><circle cx="16" cy="6" r="5" fill="{NAVY}" stroke="none"/><path d="M14 14 V30 H30 L36 44"/><path d="M8 24 A16 16 0 1 0 30 44"/></g>'
            f'{wheel(1,140)}{wheel(2,496)}</g>')
    return _svg(id, w, 300*s, "0 0 640 300", body, x, y)

def building(id, x, y, w=420, label="PACE", kind="clinic"):
    s = w/420; h = 470
    sw = max(200, len(label)*19 + 44)
    cols = 4; win = ""
    for r in range(4):
        for c in range(cols):
            if r == 3 and c in (1,2): continue
            if kind == "clinic" and r == 0 and c in (1,2): continue
            win += f'<rect x="{52+c*90}" y="{70+r*86}" width="56" height="56" rx="6" fill="{NAVY}"/>'
    roof = f'<rect x="0" y="0" width="420" height="26" rx="4" fill="{NAVY}"/>'
    extra = ""
    if kind == "clinic":
        extra = f'<rect x="186" y="34" width="48" height="48" rx="8" fill="#fff" {O}/><path d="M210 44 V72 M196 58 H224" stroke="{RED}" stroke-width="8"/>'
    if kind == "school":
        roof = f'<path d="M-10 30 L210 -60 L430 30Z" fill="{NAVY}"/><circle cx="210" cy="-6" r="22" fill="#fff" {O}/>'
    body = (f'{shadow(210,h,250)}<rect x="16" y="20" width="388" height="{h-20}" fill="#D8DFEC" {O}/>{roof}{win}'
            f'<rect x="164" y="{h-112}" width="92" height="112" fill="{NAVYD}"/><path d="M210 {h-112} V{h}" stroke="{GREY}" stroke-width="3"/>'
            f'<rect x="{210-sw/2}" y="{h-170}" width="{sw}" height="48" rx="10" fill="#fff" {O}/>'
            f'<text x="210" y="{h-137}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="28" fill="{INK}" letter-spacing="1">{label}</text>{extra}')
    return _svg(id, w, (h+70)*s, f"0 -70 420 {h+70}", body, x, y - 70*s)   # full height, so the base sits on the floor line

def desk(id, x, y, w=520):
    s = w/520
    body = (f'{shadow(260,300,270)}<rect x="0" y="170" width="520" height="22" rx="8" fill="{NAVY}"/><rect x="40" y="192" width="18" height="108" fill="{NAVY}"/><rect x="462" y="192" width="18" height="108" fill="{NAVY}"/>'
            f'<rect x="150" y="0" width="240" height="150" rx="14" fill="{NAVY}"/><rect x="164" y="14" width="212" height="122" rx="6" fill="#fff"/>'
            f'<rect x="250" y="150" width="40" height="20" fill="{NAVYD}"/>'
            f'<g id="{id}-screen"><rect x="180" y="30" width="110" height="10" rx="5" fill="{NAVY}"/><rect x="180" y="52" width="170" height="8" rx="4" fill="{LINE}"/>'
            f'<rect x="180" y="70" width="140" height="8" rx="4" fill="{LINE}"/><rect x="180" y="96" width="60" height="22" rx="6" fill="{RED}"/></g>')
    return _svg(id, w, 300*s, "0 0 520 300", body, x, y)

def doc(id, x, y, w=220, title="REPORT", lines=4, stamp=None):
    s = w/220; h = 280
    ls = "".join(f'<rect x="26" y="{70+i*34}" width="{168 - (i%2)*40}" height="10" rx="5" fill="{LINE}"/>' for i in range(lines))
    st = f'<text x="110" y="{h-24}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="15" fill="{MUTED}" letter-spacing="2">{stamp}</text>' if stamp else ""
    body = (f'<rect x="0" y="0" width="220" height="{h}" rx="12" fill="#fff" {O}/><rect x="0" y="0" width="220" height="44" rx="12" fill="{NAVY}"/><rect x="0" y="30" width="220" height="14" fill="{NAVY}"/>'
            f'<text x="110" y="29" text-anchor="middle" font-family="Inter" font-weight="700" font-size="17" fill="#fff" letter-spacing="2">{title}</text>{ls}{st}')
    return _svg(id, w, h*s, f"0 0 220 {h}", body, x, y)

def badge(id, x, y, kind="check", size=90):
    col = {"check":GREEN,"x":RED,"alert":RED,"phone":NAVY,"eye":NAVY,"chat":NAVY}[kind]
    g = {"check":'<path d="M28 47 L41 60 L64 34" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
         "x":'<path d="M32 32 L58 58 M58 32 L32 58" stroke="#fff" stroke-width="8" stroke-linecap="round"/>',
         "alert":'<rect x="40" y="20" width="10" height="34" rx="5" fill="#fff"/><circle cx="45" cy="68" r="6" fill="#fff"/>',
         "phone":'<path d="M30 24 q-6 0 -6 8 q4 22 34 36 q8 2 10 -4 l2 -8 q0 -4 -4 -6 l-10 -4 q-4 0 -6 4 q-10 -4 -14 -14 q4 -2 4 -6 l-4 -10 q-2 -4 -6 -4z" fill="#fff"/>',
         "eye":'<path d="M18 45 Q45 18 72 45 Q45 72 18 45Z" fill="#fff"/><circle cx="45" cy="45" r="10" fill="'+NAVY+'"/>',
         "chat":'<path d="M20 26 h50 q6 0 6 6 v22 q0 6 -6 6 h-30 l-12 10 v-10 h-8 q-6 0 -6 -6 v-22 q0 -6 6 -6z" fill="#fff"/>'}[kind]
    return _svg(id, size, size, "0 0 90 90", f'<circle cx="45" cy="45" r="45" fill="{col}"/>{g}', x, y)

def bubble(id, x, y, w, text, tail="left"):
    tx = 40 if tail == "left" else w-60
    body = (f'<rect x="0" y="0" width="{w}" height="86" rx="20" fill="#fff" {O}/><path d="M{tx} 84 l12 26 l16 -26z" fill="#fff" {O}/><rect x="{tx-2}" y="78" width="32" height="8" fill="#fff"/>'
            f'<text x="{w/2}" y="54" text-anchor="middle" font-family="EB Garamond" font-style="italic" font-size="34" fill="{INK}">{text}</text>')
    return _svg(id, w, 112, f"0 0 {w} 112", body, x, y)

def shield(id, x, y, size=150):
    return _svg(id, size, size*1.15, "0 0 100 115", f'<path d="M50 4 L92 18 V54 Q92 92 50 110 Q8 92 8 54 V18Z" fill="{NAVY}"/><path d="M32 56 L45 69 L70 42" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>', x, y)

def tablet(id, x, y, w=720):
    s = w/720
    body = (f'<rect x="0" y="0" width="720" height="560" rx="44" fill="{NAVY}"/><rect x="28" y="40" width="664" height="480" rx="14" fill="#fff"/>'
            f'<circle cx="360" cy="22" r="5" fill="#3A5290"/><rect x="310" y="534" width="100" height="8" rx="4" fill="#3A5290"/>')
    return _svg(id, w, 560*s, "0 0 720 560", body, x, y)

def house(id, x, y, w=380):
    s = w/380
    body = (f'{shadow(190,330,210)}<path d="M10 140 L190 20 L370 140Z" fill="{NAVY}"/><rect x="40" y="130" width="300" height="200" fill="#D8DFEC" {O}/>'
            f'<rect x="160" y="210" width="64" height="120" rx="6" fill="{NAVYD}"/><circle cx="212" cy="272" r="5" fill="{GREY}"/>'
            f'<rect x="70" y="170" width="60" height="56" rx="6" fill="{NAVY}"/><rect x="254" y="170" width="60" height="56" rx="6" fill="{NAVY}"/>')
    return _svg(id, w, 330*s, "0 0 380 330", body, x, y)

def icon(id, x, y, kind, size=90, col=None):
    """Round navy icon badge with extra kinds used in Module 1."""
    col = col or NAVY
    g = {"clock":f'<circle cx="45" cy="45" r="24" fill="none" stroke="#fff" stroke-width="6"/><path d="M45 31 V46 L55 54" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>',
         "house":'<path d="M22 44 L45 24 L68 44 V68 H22Z" fill="#fff"/><rect x="39" y="50" width="12" height="18" fill="'+col+'"/>',
         "doc":'<rect x="28" y="20" width="34" height="48" rx="5" fill="#fff"/><rect x="34" y="32" width="22" height="4" fill="'+col+'"/><rect x="34" y="42" width="22" height="4" fill="'+col+'"/><rect x="34" y="52" width="14" height="4" fill="'+col+'"/>',
         "person":'<circle cx="45" cy="32" r="11" fill="#fff"/><path d="M25 70 Q25 48 45 48 Q65 48 65 70Z" fill="#fff"/>',
         "q":'<text x="45" y="62" text-anchor="middle" font-family="Inter" font-weight="800" font-size="48" fill="#fff">?</text>',
         "lift":'<circle cx="38" cy="26" r="7" fill="#fff"/><path d="M36 36 V54 H54 L60 68" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M28 48 A16 16 0 1 0 52 66" stroke="#fff" stroke-width="5" fill="none"/>',
         "eye":'<path d="M18 45 Q45 18 72 45 Q45 72 18 45Z" fill="#fff"/><circle cx="45" cy="45" r="10" fill="'+col+'"/>',
         "chat":'<path d="M20 26 h50 q6 0 6 6 v22 q0 6 -6 6 h-30 l-12 10 v-10 h-8 q-6 0 -6 -6 v-22 q0 -6 6 -6z" fill="#fff"/>',
         "phone":'<path d="M30 24 q-6 0 -6 8 q4 22 34 36 q8 2 10 -4 l2 -8 q0 -4 -4 -6 l-10 -4 q-4 0 -6 4 q-10 -4 -14 -14 q4 -2 4 -6 l-4 -10 q-2 -4 -6 -4z" fill="#fff"/>',
         "star":'<path d="M45 18 L53 36 L72 38 L58 51 L62 70 L45 60 L28 70 L32 51 L18 38 L37 36Z" fill="#fff"/>',
         "card":'<rect x="18" y="28" width="54" height="36" rx="6" fill="#fff"/><rect x="18" y="36" width="54" height="7" fill="'+col+'"/><rect x="24" y="52" width="16" height="5" rx="2" fill="'+col+'"/>',
         "med":'<rect x="24" y="34" width="42" height="22" rx="11" fill="#fff" transform="rotate(-35 45 45)"/><path d="M38 60 L52 30" stroke="'+col+'" stroke-width="4"/>',
         "food":'<path d="M32 20 V44 M26 20 V36 Q26 44 32 44 Q38 44 38 36 V20 M32 44 V70" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M58 20 Q66 30 62 46 H58 V70" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>',
         "lock":'<rect x="26" y="40" width="38" height="30" rx="6" fill="#fff"/><path d="M33 40 V32 Q33 20 45 20 Q57 20 57 32 V40" stroke="#fff" stroke-width="6" fill="none"/>',
         "belt":'<path d="M20 26 L70 66" stroke="#fff" stroke-width="10" stroke-linecap="round"/><rect x="36" y="38" width="20" height="16" rx="4" fill="'+col+'" stroke="#fff" stroke-width="4"/>',
         "alert":'<rect x="40" y="20" width="10" height="34" rx="5" fill="#fff"/><circle cx="45" cy="68" r="6" fill="#fff"/>',
         "hand":'<path d="M30 66 V40 Q30 34 35 34 Q40 34 40 40 V30 Q40 24 45 24 Q50 24 50 30 V32 Q50 26 55 26 Q60 26 60 32 V44 Q62 38 66 40 Q70 42 68 48 L60 64 Q56 70 48 70 H36 Q30 70 30 66Z" fill="#fff"/>',
         "school":'<path d="M18 40 L45 22 L72 40Z" fill="#fff"/><rect x="24" y="40" width="42" height="28" fill="#fff"/><rect x="40" y="52" width="10" height="16" fill="'+col+'"/>',
         "cross":'<path d="M45 22 V68 M22 45 H68" stroke="#fff" stroke-width="12"/>',
         "van":'<rect x="16" y="32" width="58" height="26" rx="8" fill="#fff"/><rect x="22" y="37" width="14" height="10" rx="2" fill="'+col+'"/><rect x="40" y="37" width="14" height="10" rx="2" fill="'+col+'"/><circle cx="30" cy="60" r="7" fill="#fff" stroke="'+col+'" stroke-width="3"/><circle cx="60" cy="60" r="7" fill="#fff" stroke="'+col+'" stroke-width="3"/>',
         "users":'<circle cx="34" cy="34" r="9" fill="#fff"/><circle cx="58" cy="34" r="9" fill="#fff"/><path d="M18 66 Q18 48 34 48 Q50 48 50 66Z" fill="#fff"/><path d="M42 66 Q42 48 58 48 Q74 48 74 66Z" fill="#fff"/>',
         "flag":'<path d="M30 20 V70" stroke="#fff" stroke-width="6"/><path d="M33 22 H64 L56 34 L64 46 H33Z" fill="#fff"/>',
         "cam":'<rect x="16" y="32" width="42" height="30" rx="6" fill="#fff"/><path d="M58 40 L74 31 V63 L58 54Z" fill="#fff"/><circle cx="37" cy="47" r="8" fill="'+col+'"/>',
         "pin":'<path d="M45 72 Q24 48 24 38 A21 21 0 0 1 66 38 Q66 48 45 72Z" fill="#fff"/><circle cx="45" cy="38" r="8" fill="'+col+'"/>',
         "mic":'<rect x="36" y="18" width="18" height="34" rx="9" fill="#fff"/><path d="M28 44 Q28 62 45 62 Q62 62 62 44" stroke="#fff" stroke-width="5" fill="none"/><path d="M45 62 V72 M35 72 H55" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',
         "trash":'<rect x="24" y="26" width="42" height="7" rx="3" fill="#fff"/><rect x="38" y="19" width="14" height="7" rx="2" fill="#fff"/><path d="M29 37 H61 L58 70 H32Z" fill="#fff"/>',
         "bag":'<rect x="20" y="36" width="50" height="34" rx="7" fill="#fff"/><path d="M34 36 V28 Q34 22 40 22 H50 Q56 22 56 28 V36" stroke="#fff" stroke-width="6" fill="none"/>',
         "heart":'<path d="M45 70 Q18 50 20 34 Q22 22 34 22 Q42 22 45 30 Q48 22 56 22 Q68 22 70 34 Q72 50 45 70Z" fill="#fff"/>',
         }[kind]
    return _svg(id, size, size, "0 0 90 90", f'<circle cx="45" cy="45" r="45" fill="{col}"/>{g}', x, y)

def strike(id, x, y, size=120):
    return _svg(id, size, size, "0 0 100 100", f'<circle cx="50" cy="50" r="44" fill="none" stroke="{RED}" stroke-width="9"/><path d="M19 81 L81 19" stroke="{RED}" stroke-width="9"/>', x, y)
