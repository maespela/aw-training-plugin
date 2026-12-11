# ---------- Scene O.1 Welcome ----------
k = "o1"; a, b = win[k]
w = []  # world A: destinations
w.append(building("o1-b1", 820, 560, 300, "CLINIC", "clinic"))
w.append(building("o1-b2", 1170, 560, 300, "TREATMENT", "plain"))
w.append(building("o1-b3", 1520, 560, 300, "SCHOOL", "school"))
w.append(van("o1-van", 120, 620, 600))
html.append(f'<div id="{k}-a" class="layer"><div class="floor"></div>{"".join(w)}</div>')
show(f"#{k}-a", a, 0.5)
tl(f'tl.fromTo("#o1-van",{{x:-800}},{{x:0,duration:2.2,ease:"power2.out",immediateRender:false}},{C(k,0):.2f});')
for i, bid in enumerate(["o1-b1","o1-b2","o1-b3"]): fadein(f"#{bid}", C(k,0) + 1.6 + i*1.1, 0.6, 30)
fadeout(f"#{k}-a", C(k,1) - 0.5)
tl(f'tl.fromTo("#o1-a",{{scale:1}},{{scale:1.035,duration:{max((C(k,1))-(a),1):.2f},ease:"none",transformOrigin:"50% 55%",immediateRender:false}},{a:.2f});')
# world B: passengers who need help
w = [van("o1-van2", 160, 620, 600),
     wheelchair_person("o1-wc", 820, 500, 400, skin=2, shirt="light"),
     person("o1-drv", 1120, 430, 470, skin=0, role="driver", facing="left"),
     person("o1-p2", 1500, 430, 470, skin=3, shirt="green", facing="left", hair="#BFC4CF")]
w.append(f'<div id="o1-p2q" class="op0" style="position:absolute;left:1520px;top:300px">'
         f'<svg width="150" height="112" viewBox="0 0 150 112"><rect x="0" y="0" width="150" height="86" rx="20" fill="#fff" {O}/><path d="M110 84 l-8 24 l-18 -24z" fill="#fff" {O}/><rect x="80" y="78" width="32" height="8" fill="#fff"/>'
         f'<circle cx="45" cy="43" r="8" fill="{GREY}"/><circle cx="75" cy="43" r="8" fill="{GREY}"/><circle cx="105" cy="43" r="8" fill="{GREY}"/></svg></div>')
html.append(f'<div id="{k}-b" class="layer"><div class="floor"></div>{"".join(w)}</div>')
show(f"#{k}-b", C(k,1) - 0.4, 0.5)
fadein("#o1-wc", C(k,1) + 0.1, 0.6, 30); fadein("#o1-drv", C(k,1) + 0.8, 0.6, 30)
tl(f'tl.to("#o1-drv-arm-r",{{rotation:-35,svgOrigin:"152 130",duration:.6,ease:"power2.inOut"}},{C(k,1)+1.8:.2f});')
fadein("#o1-p2", C(k,2) + 0.2, 0.6, 30); pop("#o1-p2q", C(k,2) + 2.4)
fadeout(f"#{k}-b", C(k,3) - 0.5)
tl(f'tl.fromTo("#o1-b",{{scale:1}},{{scale:1.035,duration:{max((C(k,3))-(C(k,1) - 0.4),1):.2f},ease:"none",transformOrigin:"50% 55%",immediateRender:false}},{C(k,1) - 0.4:.2f});')
# world C: three vantage points, filmed as a camera move (wide, driver, dispatcher, manager, wide)
w = [wheelchair_person("o1-c-wc", 150, 520, 380, skin=1, shirt="teal"),
     person("o1-c-drv", 420, 440, 460, skin=4, role="driver", facing="left"),
     f'<div id="o1-bruise" class="op0" style="position:absolute;left:302px;top:612px;width:58px;height:58px;border-radius:50%;border:5px solid {RED}"></div>',
     person("o1-disp", 700, 490, 420, skin=2, shirt="navy", role="dispatcher"),
     desk("o1-desk", 820, 620, 460),
     badge("o1-ph", 1060, 440, "phone", 96),
     bubble("o1-bub", 1010, 318, 420, "I am afraid to go home."),
     person("o1-mgr", 1440, 440, 460, skin=0, role="manager", facing="left"),
     doc("o1-cmp", 1620, 470, 200, "COMPLAINT", 4, "FICTIONAL EXAMPLE"),
     label("o1-l1", 150, 160, "Driver", 40, 520), label("o1-l2", 700, 160, "Dispatcher", 40, 520), label("o1-l3", 1300, 160, "Transportation manager", 40, 560),
     shield("o1-sh", 885, 250, 150)]
css.append(".rolep{position:absolute;left:0;right:0;top:948px;text-align:center}.rolep span{display:inline-block;background:#fff;border:3px solid %s;border-radius:40px;padding:12px 34px;font-size:38px;font-weight:700;color:%s;box-shadow:0 10px 24px rgba(20,40,90,.10)}" % (NAVY, INK))
ov = "".join(f'<div id="o1-rp{i}" class="rolep op0"><span>{t_}</span></div>' for i, t_ in enumerate(["Driver", "Dispatcher", "Transportation manager"]))
html.append(f'<div id="{k}-c" class="layer"><div id="o1-cam" style="position:absolute;inset:0"><div class="floor"></div>{"".join(w)}</div>{ov}</div>')
show(f"#{k}-c", C(k,3) - 0.4, 0.5)
figs = ["#o1-c-wc", "#o1-c-drv", "#o1-disp", "#o1-desk", "#o1-mgr"]
for i, s_ in enumerate(figs): fadein(s_, C(k,3) + 0.2 + i*0.35, 0.6, 40)
def cam(at, fx, fy, s, d=1.4):
    tl(f'tl.to("#o1-cam",{{x:{(960-fx)*s:.1f},y:{(540-fy)*s:.1f},scale:{s},duration:{d},ease:"power2.inOut",transformOrigin:"50% 50%"}},{at:.2f});')
def drift(at, to, fx, fy, s):      # slow creep after each move so the shot keeps living
    tl(f'tl.to("#o1-cam",{{x:{(960-fx)*s:.1f},y:{(540-fy)*s:.1f},scale:{s},duration:{max(to-at,0.5):.2f},ease:"none",transformOrigin:"50% 50%"}},{at:.2f});')
tl('tl.set("#o1-cam",{x:0,y:0,scale:1,transformOrigin:"50% 50%"},0);')
drift(C(k,3) + 0.1, C(k,4) - 0.3, 960, 560, 1.04)
# driver notices an injury
cam(C(k,4) - 0.3, 700, 650, 1.4); drift(C(k,4) + 1.1, C(k,5) - 0.3, 690, 640, 1.45)
dim("#o1-disp, #o1-desk, #o1-mgr", C(k,4) - 0.3)
tl(f'tl.to("#o1-c-drv-arm-r",{{rotation:-30,svgOrigin:"152 130",duration:.6,ease:"power2.inOut",yoyo:true,repeat:1}},{C(k,4)+0.6:.2f});')
pop("#o1-bruise", C(k,4) + 1.4)
tl(f'tl.to("#o1-bruise",{{scale:1.25,duration:.5,ease:"sine.inOut",yoyo:true,repeat:3,transformOrigin:"50% 50%"}},{C(k,4)+2.0:.2f});')
fadein("#o1-rp0", C(k,4) + 0.3, 0.4, 10); fadeout("#o1-rp0", C(k,5) - 0.4, 0.3)
# dispatcher takes a call
cam(C(k,5) - 0.3, 1000, 620, 1.4); drift(C(k,5) + 1.1, C(k,6) - 0.3, 1010, 610, 1.45)
lit("#o1-disp, #o1-desk", C(k,5) - 0.3); dim("#o1-c-wc, #o1-c-drv", C(k,5) - 0.3)
pop("#o1-ph", C(k,5) + 0.5)
tl(f'tl.to("#o1-ph",{{rotation:12,duration:.09,yoyo:true,repeat:9,ease:"none",transformOrigin:"50% 50%"}},{C(k,5)+0.95:.2f});')
pop("#o1-bub", C(k,5) + 2.0)
fadein("#o1-rp1", C(k,5) + 0.3, 0.4, 10); fadeout("#o1-rp1", C(k,6) - 0.4, 0.3)
# manager receives a complaint
cam(C(k,6) - 0.3, 1234, 620, 1.4); drift(C(k,6) + 1.1, C(k,7) - 0.3, 1224, 610, 1.45)
lit("#o1-mgr", C(k,6) - 0.3); dim("#o1-disp, #o1-desk", C(k,6) - 0.3); tl(f'tl.to("#o1-bub",{{opacity:0,duration:.4}},{C(k,6):.2f});')
tl(f'tl.set("#o1-cmp",{{opacity:0}},0);'); tl(f'tl.fromTo("#o1-cmp",{{opacity:0,x:260,rotation:8}},{{opacity:1,x:0,rotation:0,duration:.9,ease:"power3.out",immediateRender:false}},{C(k,6)+1.0:.2f});')
fadein("#o1-rp2", C(k,6) + 0.3, 0.4, 10); fadeout("#o1-rp2", C(k,7) - 0.4, 0.3)
# pull back: all three roles, one responsibility
cam(C(k,7) - 0.3, 960, 540, 1.0, 1.6); drift(C(k,7) + 1.3, C(k,8), 960, 560, 1.03)
lit("#o1-c-wc, #o1-c-drv, #o1-disp, #o1-desk", C(k,7) - 0.3)
for i in range(3): fadein(f"#o1-l{i+1}", C(k,7) + 0.6 + i*0.3, 0.5, 14)
pop("#o1-sh", C(k,7) + 1.8)
fadeout(f"#{k}-c", C(k,8) - 0.5)
# world D: recognize / respond / report
items = [("eye","Recognize possible abuse"),("chat","Respond to a concern"),("phone","Meet your reporting duties")]
w = []
for i, (ic, t_) in enumerate(items):
    cx = 360 + i*600
    w.append(f'<div id="o1-d{i}" class="op0" style="position:absolute;left:{cx-230}px;top:330px;width:460px;height:420px;background:#fff;border-radius:28px;border:3px solid {NAVY};box-shadow:0 18px 40px rgba(20,40,90,.10)"></div>')
    w.append(badge(f"o1-di{i}", cx-70, 380, ic, 140))
    w.append(label(f"o1-dl{i}", cx-210, 580, t_, 40, 420))
html.append(f'<div id="{k}-d" class="layer">{"".join(w)}</div>')
show(f"#{k}-d", C(k,8) - 0.4, 0.5)
ss = dict((s_[0], s_[2]) for s_ in SCENES)["o1"][8]; per = L("o1", 8) / 3
for i in range(3): fadein(f"#o1-d{i}", C(k,8) + 0.4 + i*per, 0.5, 30); pop(f"#o1-di{i}", C(k,8) + 0.6 + i*per); fadein(f"#o1-dl{i}", C(k,8) + 0.8 + i*per, 0.5, 10)
fadeout(f"#{k}-d", C(k,9) - 0.5)
tl(f'tl.fromTo("#o1-d",{{scale:1}},{{scale:1.035,duration:{max((C(k,9))-(C(k,8) - 0.4),1):.2f},ease:"none",transformOrigin:"50% 55%",immediateRender:false}},{C(k,8) - 0.4:.2f});')
# world E: two states
w = []
for i, (st_, sub) in enumerate([("California","Its own reporting law"),("Hawaii","Its own reporting law")]):
    x0 = 300 + i*760
    w.append(f'<div id="o1-e{i}" class="op0" style="position:absolute;left:{x0}px;top:250px;width:560px;height:560px">'
             f'<div style="position:absolute;left:254px;top:120px;width:52px;height:440px;background:{NAVY};border-radius:8px"></div>'
             f'<div style="position:absolute;left:30px;top:150px;width:500px;height:150px;background:{"#fff"};border:4px solid {NAVY};border-radius:18px;box-shadow:0 14px 30px rgba(20,40,90,.12)">'
             f'<div style="position:absolute;left:0;right:0;top:34px;text-align:center;font-family:EB Garamond;font-weight:500;font-size:64px;color:{NAVY}">{st_}</div></div>'
             f'<div style="position:absolute;left:120px;top:440px;width:320px;height:22px;background:#14285A;opacity:.09;border-radius:50%"></div></div>')
    w.append(doc(f"o1-ed{i}", x0 + 170, 610, 140, "STATE LAW", 3))
w.append(person("o1-e-p", 860, 430, 470, skin=2, shirt="navy", role="driver"))
w.append(badge("o1-e-ok", 1010, 360, "check", 96))
html.append(f'<div id="{k}-e" class="layer"><div class="floor"></div>{"".join(w)}</div>')
show(f"#{k}-e", C(k,9) - 0.4, 0.5)
fadein("#o1-e0", C(k,9) + 1.0, 0.6, 30); fadein("#o1-e1", C(k,9) + 2.2, 0.6, 30)
pop("#o1-ed0", C(k,10) + 1.2); pop("#o1-ed1", C(k,10) + 1.8)
tl(f'tl.set("#o1-e-p",{{opacity:0}},{C(k,9)-0.4:.2f});'); fadein("#o1-e-p", C(k,11), 0.6, 30)
tl(f'tl.to("#o1-e0",{{x:-120,duration:.8,ease:"power2.inOut"}},{C(k,11):.2f});'); tl(f'tl.to("#o1-e1",{{x:120,duration:.8,ease:"power2.inOut"}},{C(k,11):.2f});')
pop("#o1-e-ok", C(k,12) + 0.6)
fadeout(f"#{k}-e", b - 0.6)
tl(f'tl.fromTo("#o1-e",{{scale:1}},{{scale:1.035,duration:{max((b)-(C(k,9) - 0.4),1):.2f},ease:"none",transformOrigin:"50% 55%",immediateRender:false}},{C(k,9) - 0.4:.2f});')

