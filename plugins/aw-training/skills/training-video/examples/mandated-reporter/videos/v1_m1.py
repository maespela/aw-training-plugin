# ================= 1.1 What is a mandated reporter? =================
k = "m1s1"; a, z = win[k]
# A: term + definition (s0-s1)
it = [term("m1a-t", "Mandated reporter", 170, 84),
      person("m1a-p", 620, 430, 470, skin=1, role="driver"),
      doc("m1a-d", 900, 520, 200, "REPORT", 4),
      building("m1a-b", 1240, 430, 360, "AGENCY", "plain"),
      f'<svg id="m1a-arr" class="op0" style="position:absolute;left:1110px;top:610px" width="120" height="40" viewBox="0 0 120 40"><path d="M4 20 H100" stroke="{NAVY}" stroke-width="6" stroke-dasharray="12 10"/><path d="M96 6 L116 20 L96 34Z" fill="{NAVY}"/></svg>']
world(k, "a", it, a + 0.4, C(k,2))
fadein("#m1a-t", C(k,0) + 0.2, 0.6, 20)
fadein("#m1a-p", C(k,1), 0.6, 30); pop("#m1a-d", C(k,1) + 2.2); fadein("#m1a-b", C(k,1) + 3.6, 0.6, 30); fadein("#m1a-arr", C(k,1) + 5.0, 0.5, 0)
# B: doctors nurses teachers -> wider circle (s2-s4)
xs = [150, 400, 650]
it = [person("m1b-doc", 150, 430, 470, skin=2, shirt="light"), person("m1b-nur", 400, 430, 470, skin=3, shirt="teal"), person("m1b-tch", 650, 430, 470, skin=0, shirt="green", hair="#3B2A20"),
      pillc("m1b-l1", 250, 290, "Doctor", 230), pillc("m1b-l2", 500, 290, "Nurse", 230), pillc("m1b-l3", 750, 290, "Teacher", 230),
      f'<div id="m1b-div" class="op0" style="position:absolute;left:955px;top:300px;width:3px;height:590px;background:{LINE}"></div>',
      person("m1b-kid", 1050, 590, 310, skin=4, shirt="red", hair="#2A1C14"),
      person("m1b-old", 1230, 430, 470, skin=2, shirt="grey", hair="#C9CDD6"),
      wheelchair_person("m1b-wc", 1460, 500, 400, skin=0, shirt="teal"),
      pillc("m1b-l4", 1350, 180, "Children, older adults, people with disabilities", 820),
      pillc("m1b-ca", 1350, 290, "California: even temporary care", 620, True)]
world(k, "b", it, C(k,2), C(k,5))
for i, s_ in enumerate(["#m1b-doc","#m1b-nur","#m1b-tch"]): fadein(s_, C(k,2) + 0.4 + i*0.9, 0.5, 30); fadein(f"#m1b-l{i+1}", C(k,2) + 0.6 + i*0.9, 0.4, 10)
fadein("#m1b-div", C(k,3), 0.4, 0)
fadein("#m1b-kid", C(k,3) + 2.4, 0.5, 30); fadein("#m1b-old", C(k,3) + 3.1, 0.5, 30); fadein("#m1b-wc", C(k,3) + 3.8, 0.5, 30); fadein("#m1b-l4", C(k,3) + 4.6, 0.5, 10)
dim("#m1b-doc, #m1b-nur, #m1b-tch, #m1b-l1, #m1b-l2, #m1b-l3", C(k,4))
pop("#m1b-ca", C(k,4) + 0.6)
# C: passenger boards, relies on driver (s5-s7)
it = [van("m1c-van", 180, 620, 600), wheelchair_person("m1c-wc", 860, 500, 400, skin=3, shirt="light", facing="left"),
      person("m1c-drv", 1130, 430, 470, skin=0, role="driver", facing="left"),
      icon("m1c-i1", 1330, 270, "lift", 90), pill("m1c-p1", 1440, 285, "Mobility assistance"),
      icon("m1c-i2", 1330, 400, "eye", 90), pill("m1c-p2", 1440, 415, "Supervision"),
      icon("m1c-i3", 1330, 530, "flag", 90), pill("m1c-p3", 1440, 545, "Safe arrival"),
      shield("m1c-sh", 1095, 230, 130)]
world(k, "c", it, C(k,5), C(k,8))
tl(f'tl.fromTo("#m1c-van",{{x:-700}},{{x:0,duration:2,ease:"power2.out",immediateRender:false}},{C(k,5):.2f});')
fadein("#m1c-wc", C(k,5) + 1.4, 0.5, 30); fadein("#m1c-drv", C(k,5) + 1.9, 0.5, 30)
per = L(k,6) / 4
for i in range(3): pop(f"#m1c-i{i+1}", C(k,6) + per*(i+1)); fadein(f"#m1c-p{i+1}", C(k,6) + per*(i+1) + 0.15, 0.4, 0)
tl(f'tl.to("#m1c-wc",{{x:-50,duration:1.6,ease:"power1.inOut"}},{C(k,6)+per:.2f});')
tl(f'tl.to("#m1c-drv",{{x:-50,duration:1.6,ease:"power1.inOut"}},{C(k,6)+per:.2f});')
pop("#m1c-sh", C(k,7) + 0.8)
# D: Hawaii + law and duties (s8-s9)
it = [pillc("m1d-hi", 960, 150, "Hawaii", 260),
      building("m1d-b1", 300, 430, 400, "MEDICAL", "clinic"), building("m1d-b2", 780, 430, 400, "SOCIAL SERVICES", "plain"),
      person("m1d-emp", 1230, 430, 470, skin=4, shirt="navy"),
      doc("m1d-law", 1440, 530, 180, "THE LAW", 3), doc("m1d-job", 1660, 530, 180, "YOUR DUTIES", 3),
      f'<div id="m1d-plus" class="op0" style="position:absolute;left:1626px;top:620px;font-size:48px;font-weight:800;color:{RED}">+</div>']
world(k, "d", it, C(k,8), C(k,10))
fadein("#m1d-hi", C(k,8), 0.5, 10); fadein("#m1d-b1", C(k,8) + 1.6, 0.5, 30); fadein("#m1d-b2", C(k,8) + 2.4, 0.5, 30); fadein("#m1d-emp", C(k,8) + 3.4, 0.5, 30)
dim("#m1d-b1, #m1d-b2", C(k,9)); pop("#m1d-law", C(k,9) + 2.6); pop("#m1d-plus", C(k,9) + 3.2); pop("#m1d-job", C(k,9) + 3.6)
# E: everyone at America West (s10-s11)
it = [person("m1e-drv", 200, 430, 470, skin=0, role="driver"), person("m1e-att", 470, 430, 470, skin=3, shirt="navy"),
      person("m1e-dsp", 860, 430, 470, skin=2, role="dispatcher"), person("m1e-sup", 1250, 430, 470, skin=1, role="supervisor"),
      person("m1e-mgr", 1520, 430, 470, skin=4, role="manager"),
      shield("m1e-sh", 895, 200, 130),
      pillc("m1e-p1", 435, 300, "Work with passengers", 420), pillc("m1e-p2", 960, 300, "Coordinate remotely", 400), pillc("m1e-p3", 1485, 300, "Supervise others", 360)]
world(k, "e", it, C(k,10), z)
for i, s_ in enumerate(["#m1e-drv","#m1e-att","#m1e-dsp","#m1e-sup","#m1e-mgr"]): fadein(s_, C(k,10) + 0.3 + i*0.5, 0.5, 30)
pop("#m1e-sh", C(k,10) + 3.4)
tl(f'tl.to("#m1e-sh",{{opacity:0,duration:.4}},{C(k,11)-0.2:.2f});')
per = L(k,11) / 3.4
dim("#m1e-dsp, #m1e-sup, #m1e-mgr", C(k,11)); fadein("#m1e-p1", C(k,11) + 0.3, 0.4, 10)
lit("#m1e-dsp", C(k,11) + per*1.2); dim("#m1e-drv, #m1e-att", C(k,11) + per*1.2); fadein("#m1e-p2", C(k,11) + per*1.2, 0.4, 10)
lit("#m1e-sup, #m1e-mgr", C(k,11) + per*2.3); dim("#m1e-dsp", C(k,11) + per*2.3); fadein("#m1e-p3", C(k,11) + per*2.3, 0.4, 10)
lit("#m1e-drv, #m1e-att, #m1e-dsp", z - 2.0)

# ================= 1.2 Reasonable suspicion =================
k = "m1s2"; a, z = win[k]
# A: term + pickup + bruises + statement (s0-s3)
it = [term("m2a-t", "Reasonable suspicion", 150, 84),
      house("m2a-h", 1380, 570, 380),
      van("m2a-van", 140, 620, 600),
      wheelchair_person("m2a-wc", 860, 500, 400, skin=2, shirt="light"),
      person("m2a-drv", 1130, 430, 470, skin=0, role="driver", facing="left"),
      f'<div id="m2a-bz" class="op0" style="position:absolute;left:982px;top:640px;width:76px;height:76px;border-radius:50%;border:5px solid {RED}"></div>',
      icon("m2a-bub", 900, 370, "chat", 96), icon("m2a-bh", 1006, 340, "house", 72, RED)]
world(k, "a", it, a + 0.4, C(k,4))
fadein("#m2a-t", C(k,0) + 0.2, 0.6, 20)
tl(f'tl.to("#m2a-t",{{y:-30,opacity:0,duration:.5}},{C(k,1)-0.3:.2f});')
tl(f'tl.fromTo("#m2a-van",{{x:-700}},{{x:0,duration:2,ease:"power2.out",immediateRender:false}},{C(k,1):.2f});')
fadein("#m2a-h", C(k,1) + 0.3, 0.5, 20); fadein("#m2a-wc", C(k,1) + 1.6, 0.5, 30); fadein("#m2a-drv", C(k,1) + 2.0, 0.5, 30)
pop("#m2a-bz", C(k,2) + 2.2)
pop("#m2a-bub", C(k,3) + 2.2); pop("#m2a-bh", C(k,3) + 3.4)
# B: what you don't know (s4-s6)
it = [house("m2b-h", 1180, 500, 460), strike("m2b-x", 1340, 300, 130),
      icon("m2b-q1", 1120, 420, "q", 80), icon("m2b-q2", 1660, 460, "q", 80), icon("m2b-q3", 1620, 300, "q", 80),
      person("m2b-drv", 420, 430, 470, skin=0, role="driver"),
      wheelchair_person("m2b-wc", 640, 500, 400, skin=2, shirt="light"),
      badge("m2b-ok", 640, 300, "check", 110), pillc("m2b-l", 700, 190, "May be enough to suspect abuse", 600)]
world(k, "b", it, C(k,4), C(k,7))
fadein("#m2b-h", C(k,4), 0.5, 20); fadein("#m2b-drv", C(k,4), 0.5, 30); fadein("#m2b-wc", C(k,4), 0.5, 30)
tl(f'tl.set("#m2b-x",{{opacity:0}},0);'); pop("#m2b-x", C(k,4) + 0.8)
pop("#m2b-q1", C(k,5) + 0.6); pop("#m2b-q2", C(k,5) + 1.1); pop("#m2b-q3", C(k,5) + 1.6)
dim("#m2b-h, #m2b-x, #m2b-q1, #m2b-q2, #m2b-q3", C(k,6)); pop("#m2b-ok", C(k,6) + 0.6); fadein("#m2b-l", C(k,6) + 0.9, 0.4, 10)
# C: what you don't need to do, who decides (s7-s9)
it = [doc("m2c-d1", 230, 330, 200, "PROOF", 4), strike("m2c-x1", 260, 380, 140),
      icon("m2c-d2", 575, 360, "person", 130), strike("m2c-x2", 570, 355, 140),
      icon("m2c-d3", 885, 360, "q", 130), strike("m2c-x3", 880, 355, 140),
      pillc("m2c-l1", 330, 640, "Prove it", 240), pillc("m2c-l2", 640, 640, "Who did it", 260), pillc("m2c-l3", 950, 640, "Was it a crime", 300),
      building("m2c-b1", 1180, 430, 320, "APS / CPS", "plain"), building("m2c-b2", 1530, 430, 320, "POLICE", "plain"),
      pillc("m2c-l4", 1515, 250, "They decide", 300)]
world(k, "c", it, C(k,7), C(k,10))
fadein("#m2c-d1", C(k,7) + 0.4, 0.5, 20); fadein("#m2c-l1", C(k,7) + 0.6, 0.4, 10); pop("#m2c-x1", C(k,7) + 2.2)
pop("#m2c-d2", C(k,8) + 0.5); fadein("#m2c-l2", C(k,8) + 0.7, 0.4, 10); pop("#m2c-x2", C(k,8) + 1.8)
pop("#m2c-d3", C(k,8) + 3.0); fadein("#m2c-l3", C(k,8) + 3.2, 0.4, 10); pop("#m2c-x3", C(k,8) + 4.2)
fadein("#m2c-b1", C(k,9) + 0.6, 0.5, 30); fadein("#m2c-b2", C(k,9) + 1.4, 0.5, 30); fadein("#m2c-l4", C(k,9) + 2.2, 0.4, 10)
# D: sources + no assumptions + report (s10-s13)
it = [badge("m2d-i1", 360, 300, "eye", 140), badge("m2d-i2", 890, 300, "chat", 140), icon("m2d-i3", 1420, 300, "doc", 140),
      pillc("m2d-l1", 430, 480, "What you observed", 400), pillc("m2d-l2", 960, 480, "What a passenger said", 440), pillc("m2d-l3", 1490, 480, "Another credible source", 470), pillc("m2d-top", 960, 170, "A legitimate reason for concern", 600)]
world(k, "d", it, C(k,10), C(k,12), floor=False)
per = L(k,11) / 3.3
fadein("#m2d-top", C(k,10) + 0.3, 0.5, 10)
for i in range(3): pop(f"#m2d-i{i+1}", C(k,11) + 0.4 + per*i); fadein(f"#m2d-l{i+1}", C(k,11) + 0.6 + per*i, 0.4, 10)
it = [person("m2e-p1", 240, 430, 470, skin=3, shirt="grey", hair="#C9CDD6"), wheelchair_person("m2e-p2", 470, 500, 400, skin=1, shirt="teal"),
      person("m2e-p3", 770, 430, 470, skin=0, shirt="green"), person("m2e-p4", 1000, 430, 470, skin=2, shirt="light", hair="#6B4A2B"),
      pillc("m2e-l", 700, 220, "No assumptions", 380),
      person("m2e-drv", 1330, 430, 470, skin=4, role="driver", facing="left"), badge("m2e-ph", 1560, 380, "phone", 100), doc("m2e-doc", 1580, 520, 180, "REPORT", 3)]
world(k, "e", it, C(k,12), z)
for i in range(4): fadein(f"#m2e-p{i+1}", C(k,12) + 0.4 + i*0.7, 0.5, 30)
fadein("#m2e-l", C(k,12) + 3.4, 0.4, 10)
fadein("#m2e-drv", C(k,12) + L("m1s2",12)*0.55, 0.5, 30); pop("#m2e-ph", C(k,12) + L("m1s2",12)*0.72); pop("#m2e-doc", C(k,12) + L("m1s2",12)*0.86)

# ================= 1.3 Federal requirements and passenger rights =================
k = "m1s3"; a, z = win[k]
it = [building("m3a-b", 180, 430, 400, "PACE", "clinic"), doc("m3a-d", 650, 490, 210, "FEDERAL RULES", 4),
      term("m3a-t", "Program of All-Inclusive Care for the Elderly", 170, 60),
      person("m3a-p", 950, 430, 470, skin=2, shirt="grey", hair="#C9CDD6"), shield("m3a-sh", 1180, 330, 120),
      pill("m3a-r1", 1340, 340, "Respectful treatment"), pill("m3a-r2", 1340, 450, "Protection from abuse"), pill("m3a-r3", 1340, 560, "No inappropriate restraints")]
world(k, "a", it, a + 0.4, C(k,3))

tl(f'tl.set("#m3a-b, #m3a-d",{{x:380}},0);')
fadein("#m3a-b", C(k,0) + 0.3, 0.5, 30); pop("#m3a-d", C(k,0) + 2.6)
tl(f'tl.to("#m3a-b, #m3a-d",{{x:0,duration:1,ease:"power2.inOut"}},{C(k,2)-0.6:.2f});')
fadein("#m3a-t", C(k,1) + 1.2, 0.6, 20)
fadein("#m3a-p", C(k,2) + 0.2, 0.5, 30); pop("#m3a-sh", C(k,2) + 1.0)
per = L(k,2) / 3.6
for i in range(3): fadein(f"#m3a-r{i+1}", C(k,2) + 1.6 + per*i*0.9, 0.4, 0)
it = [van("m3b-van", 160, 620, 600), wheelchair_person("m3b-wc", 840, 500, 400, skin=0, shirt="light", facing="left"),
      person("m3b-drv", 1100, 430, 470, skin=3, role="driver", facing="left"),
      badge("m3b-c1", 1360, 300, "check", 80), pill("m3b-p1", 1460, 308, "Safe"),
      badge("m3b-c2", 1360, 410, "check", 80), pill("m3b-p2", 1460, 418, "Accessible"),
      badge("m3b-c3", 1360, 520, "check", 80), pill("m3b-p3", 1460, 528, "Appropriate"),
      badge("m3b-chat", 1160, 300, "chat", 96)]
world(k, "b", it, C(k,3), C(k,5))
tl(f'tl.fromTo("#m3b-van",{{x:-700}},{{x:0,duration:2,ease:"power2.out",immediateRender:false}},{C(k,3):.2f});')
fadein("#m3b-wc", C(k,3) + 0.8, 0.5, 30); fadein("#m3b-drv", C(k,3) + 1.2, 0.5, 30)
per = L(k,3) / 4
for i in range(3): pop(f"#m3b-c{i+1}", C(k,3) + per*(i+1.2)); fadein(f"#m3b-p{i+1}", C(k,3) + per*(i+1.2) + 0.15, 0.4, 0)
pop("#m3b-chat", C(k,4) + 1.4)
tl(f'tl.to("#m3b-wc",{{x:-50,duration:1.6,ease:"power1.inOut"}},{C(k,4)+2.8:.2f});')
tl(f'tl.to("#m3b-drv",{{x:-50,duration:1.6,ease:"power1.inOut"}},{C(k,4)+2.8:.2f});')
it = [building("m3c-b", 260, 430, 440, "CARE FACILITY", "clinic"), van("m3c-van", 780, 640, 560)]
world(k, "c", it, C(k,5), C(k,7))
fadein("#m3c-b", C(k,5) + 0.3, 0.5, 30); tl(f'tl.fromTo("#m3c-van",{{x:-500,opacity:0}},{{x:0,opacity:1,duration:1.8,ease:"power2.out",immediateRender:false}},{C(k,5)+0.8:.2f});')
tl(f'tl.set("#m3c-van",{{opacity:0}},0);')
it = [wheelchair_person("m3d-wc", 700, 500, 400, skin=4, shirt="teal"), person("m3d-drv", 1000, 430, 470, skin=1, role="driver", facing="left"),
      shield("m3d-sh", 900, 230, 150),
      badge("m3d-ph", 1320, 470, "phone", 100), doc("m3d-doc", 1460, 450, 200, "REPORT", 3),
      icon("m3d-n1", 300, 300, "clock", 120), icon("m3d-n2", 900, 300, "chat", 120), icon("m3d-n3", 1500, 300, "star", 120),
      strike("m3d-x1", 290, 290, 140), strike("m3d-x2", 890, 290, 140), strike("m3d-x3", 1490, 290, 140),
      pillc("m3d-l1", 360, 480, "Scheduling", 280), pillc("m3d-l2", 960, 480, "Customer complaints", 420), pillc("m3d-l3", 1560, 480, "Company reputation", 400),
      pillc("m3d-l4", 960, 640, "Never a reason to skip a required report", 760, True)]
world(k, "d", it, C(k,7), z)
fadein("#m3d-wc", C(k,7) + 0.3, 0.5, 30); fadein("#m3d-drv", C(k,7) + 0.8, 0.5, 30); pop("#m3d-sh", C(k,7) + 3.0)
pop("#m3d-ph", C(k,8) + 2.2); pop("#m3d-doc", C(k,8) + 3.4)
tl(f'tl.to("#m3d-wc, #m3d-drv, #m3d-sh, #m3d-ph, #m3d-doc",{{opacity:0,duration:.4}},{C(k,9)-0.1:.2f});')
per = L(k,9) / 4
for i in range(3): pop(f"#m3d-n{i+1}", C(k,9) + 0.3 + per*(i+0.6)); fadein(f"#m3d-l{i+1}", C(k,9) + 0.4 + per*(i+0.6), 0.4, 10); pop(f"#m3d-x{i+1}", C(k,9) + 0.9 + per*(i+0.6))
fadein("#m3d-l4", C(k,9) + per*3.4, 0.5, 10)
