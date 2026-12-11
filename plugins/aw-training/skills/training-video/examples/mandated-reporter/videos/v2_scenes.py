def bld(id, x, w, label, kind="plain"): return building(id, x, 900 - 470*w/420, w, label, kind)
def hse(id, x, w=380): return house(id, x, 900 - 330*w/380, w)
P  = lambda id, x, **kw: person(id, x, 430, 470, **kw)
WC = lambda id, x, **kw: wheelchair_person(id, x, 500, 400, **kw)
KID = lambda id, x, **kw: person(id, x, 590, 310, **kw)

# ---------------- Vulnerable populations ----------------
k = "p"
F(k, "a", 0, 4, [
  (term("pa-t", "Who may need added protection", 150, 66), 0, 0.3, "fade"),
  (pillc("pa-ca", 960, 150, "California", 280), 1, 0, "fade"), ("hide", "#pa-t", 1, -0.01),
  (P("pa-e", 300, skin=2, shirt="grey", hair="#C9CDD6"), 1, 0.6, "rise"), (pillc("pa-l1", 400, 210, "Elder: 65 or older"), 1, 1.2, "fade"),
  (WC("pa-d", 790, skin=0, shirt="teal"), 2, 0.6, "rise"), (pillc("pa-l2", 900, 320, "Dependent adult: 18 to 64, with limitations"), 2, 1.4, "fade"),
  (bld("pa-h", 1300, 360, "HOSPITAL", "clinic"), 3, 0.2, "rise"), (pillc("pa-l3", 1500, 210, "Certain inpatients"), 3, 0.6, "fade"),
])
F(k, "b", 4, 7, [
  (pillc("pb-hi", 650, 150, "Hawaii", 240), 4, 0, "fade"),
  (WC("pb-v", 520, skin=3, shirt="light"), 4, 0.6, "rise"), (pillc("pb-l1", 650, 300, "Vulnerable adult: 18 or older, with an impairment"), 5, 0.4, "fade"),
  (f'<div id="pb-div" class="op0" style="position:absolute;left:1180px;top:150px;width:3px;height:740px;background:{LINE}"></div>', 6, 0, "fade"),
  (KID("pb-c", 1400, skin=4, shirt="red", hair="#2A1C14"), 6, 0.2, "rise"), (pillc("pb-l2", 1480, 300, "Children: separate laws"), 6, 0.8, "fade"),
])
F(k, "c", 7, None, [
  (P("pc-1", 180, skin=2, shirt="grey", hair="#C9CDD6"), 7, 0.2, "rise"), (WC("pc-2", 420, skin=0, shirt="teal"), 7, 0.6, "rise"),
  (KID("pc-3", 760, skin=4, shirt="red", hair="#2A1C14"), 7, 1.0, "rise"), (P("pc-4", 940, skin=3, shirt="green"), 7, 1.4, "rise"),
  (P("pc-d", 1380, skin=1, role="driver", facing="left"), 7, 1.8, "rise"),
  (badge("pc-ok", 470, 330, "check", 100), 8, -0.5, "pop"),
  (pillc("pc-l", 960, 180, "Respect their independence and rights"), 9, 0.3, "fade"),
])

# ---------------- Physical abuse ----------------
k = "ph"
F(k, "a", 0, 2, [
  (term("pha-t", "Physical abuse", 170, 84), 0, 0.2, "fade"),
  (pillc("pha-1", 560, 420, "Striking", 240, True), 1, -0.25, "pop"), (pillc("pha-2", 960, 420, "Pushing", 240, True), 1, -0.45, "pop"),
  (pillc("pha-3", 1360, 420, "Excessive force", 340, True), 1, -0.7, "pop"),
  (P("pha-p", 860, skin=3, shirt="light", hair="#6B4A2B"), 0, 1.2, "rise"),
  ("hide", "#pha-p", 1, 0),
])
F(k, "b", 2, 3, [
  *[(h, 2, -0.2 - 0.22*n, "pop") for n, h in enumerate(row("phb-i", [420, 960, 1500], 360, ["house", "cross", "van"], 150))],
  (pillc("phb-1", 420, 560, "At home"), 2, -0.25, "fade"), (pillc("phb-2", 960, 560, "In a healthcare facility"), 2, -0.47, "fade"),
  (pillc("phb-3", 1500, 560, "During transportation"), 2, -0.69, "fade"),
], floor=False)
F(k, "c", 3, 7, [
  (P("phc-p", 560, skin=0, shirt="teal"), 3, 0.2, "rise"),
  (f'<div id="phc-bz" class="op0" style="position:absolute;left:576px;top:592px;width:70px;height:70px;border-radius:50%;border:5px solid {RED}"></div>', 4, 0.4, "pop"),
  (icon("phc-i1", 960, 290, "alert", 90, RED), 4, 0.2, "pop"), (pill("phc-l1", 1070, 305, "Unexplained injuries"), 4, 0.35, "fade"),
  (icon("phc-i2", 960, 430, "hand", 90, RED), 5, 0.2, "pop"), (pill("phc-l2", 1070, 445, "Discomfort when touched"), 5, 0.35, "fade"),
  (icon("phc-i3", 960, 570, "users", 90, RED), 6, 0.2, "pop"), (pill("phc-l3", 1070, 585, "Fear of a caregiver"), 6, 0.35, "fade"),
])
F(k, "d", 7, 10, [
  (pillc("phd-s", 960, 150, "Scenario", 220), 7, 0, "fade"),
  (hse("phd-h", 1520, 340), 7, 0.2, "rise"), (van("phd-v", 120, 620, 560), 7, 0.4, "rise"),
  (P("phd-d", 760, skin=2, role="driver"), 7, 1.0, "rise"),
  (P("phd-c", 1050, skin=4, shirt="grey", hair="#3B2A20", facing="right"), 8, 0.6, "rise"),
  (P("phd-p", 1250, skin=1, shirt="light", hair="#C9CDD6", facing="left"), 8, 0.6, "rise"),
  (icon("phd-a", 1205, 300, "alert", 90, RED), 8, -0.55, "pop"),
  (bubble("phd-b", 1345, 290, 150, "Stop.", "left"), 8, -0.75, "pop"),
  (badge("phd-ph", 880, 330, "phone", 96), 9, -0.6, "pop"),
])
F(k, "e", 10, None, [
  (P("phe-p", 400, skin=3, shirt="green", hair="#BFC4CF"), 10, 0.2, "rise"),
  (icon("phe-i1", 760, 300, "med", 100), 11, 0.3, "pop"), (pill("phe-l1", 880, 318, "Medical conditions or medications"), 11, 0.5, "fade"),
  (icon("phe-i2", 760, 440, "cross", 100), 12, 0.3, "pop"), (pill("phe-l2", 880, 458, "A recent fall or procedure"), 12, 0.5, "fade"),
  ("dim", "#phe-i1, #phe-l1, #phe-i2, #phe-l2", 13, 0),
  (pillc("phe-l3", 1060, 160, "An injury alone isn't always abuse"), 13, 0.2, "fade"),
  (badge("phe-i3", 760, 580, "chat", 100), 14, -0.3, "pop"), (pill("phe-l4", 880, 598, "Statements and circumstances"), 14, -0.35, "fade"),
  (badge("phe-ok", 520, 320, "check", 100), 15, 0.4, "pop"),
  (pill("phe-l5", 880, 720, "Reasonable grounds: report", cls="green"), 15, 0.8, "fade"),
])

# ---------------- Emotional abuse ----------------
k = "em"
F(k, "a", 0, 2, [
  (term("ema-t", "Emotional and psychological abuse", 170, 72), 0, 0.2, "fade"),
  *[(pillc(f"ema-{n}", cx, 420, t, None, True), 1, -0.15 - 0.2*n, "pop") for n, (cx, t) in enumerate([(420, "Threatening"), (790, "Intimidating"), (1150, "Humiliating"), (1500, "Frightening")])],
], floor=False)
F(k, "b", 2, 5, [
  (pillc("emb-s", 960, 150, "Scenario", 220), 2, 0, "fade"),
  (van("emb-v", 120, 620, 560), 2, 0.2, "rise"), (WC("emb-w", 760, skin=2, shirt="light", hair="#C9CDD6"), 2, 0.5, "rise"),
  (P("emb-d", 1080, skin=4, role="driver", facing="left"), 2, 0.8, "rise"),
  (bubble("emb-b", 1190, 300, 300, "Move faster!", "left"), 2, -0.55, "pop"),
  (icon("emb-c", 860, 360, "clock", 80), 3, 0.5, "pop"),
  (icon("emb-x", 1340, 180, "alert", 90, RED), 4, 0.6, "pop"), (pill("emb-l", 1450, 195, "Inappropriate"), 4, 0.8, "fade", ),
])
F(k, "c", 5, 8, [
  (desk("emc-k", 760, 620, 460), 5, 0.1, "rise"), (P("emc-p", 580, skin=2, role="dispatcher"), 5, 0.1, "rise"),
  (badge("emc-ph", 990, 440, "phone", 96), 5, 0.6, "pop"),
  (bld("emc-n", 1380, 360, "NURSING HOME"), 5, -0.6, "rise"), (icon("emc-a", 1500, 300, "alert", 90, RED), 5, -0.75, "pop"),
  ("dim", "#emc-n, #emc-a", 6, 0),
  (pillc("emc-l1", 960, 160, "Silenced or spoken to degradingly"), 6, 0.6, "fade"),
  (pillc("emc-l2", 960, 260, "Repeated behavior, fear of a caregiver"), 7, 0.4, "fade"),
])
F(k, "d", 8, None, [
  (P("emd-a", 420, skin=1, shirt="green"), 8, 0.2, "rise"), (P("emd-b", 640, skin=3, shirt="grey", facing="left"), 8, 0.2, "rise"),
  (pillc("emd-l1", 640, 220, "One disagreement", 380), 8, 0.6, "fade"),
  (doc("emd-in", 900, 470, 200, "INTERNAL", 4), 9, 0.4, "pop"), (pillc("emd-l2", 1000, 760, "A service issue"), 9, 0.6, "fade"),
  (doc("emd-ex", 1500, 470, 200, "REPORT", 4), 9, -0.55, "pop"), (pillc("emd-l3", 1600, 760, "Report if threshold is met"), 9, -0.6, "fade"),
])

# ---------------- Sexual abuse ----------------
k = "sx"
F(k, "a", 0, 2, [
  (term("sxa-t", "Sexual abuse", 170, 84), 0, 0.2, "fade"),
  (pillc("sxa-1", 960, 320, "Unwanted contact, assault or exploitation"), 0, -0.6, "fade"),
  (WC("sxa-w", 640, skin=3, shirt="teal"), 1, 0.4, "rise"), (P("sxa-c", 960, skin=0, shirt="grey", facing="left"), 1, 0.8, "rise"),
  (icon("sxa-i", 1180, 470, "users", 90, RED), 1, -0.6, "pop"), (pill("sxa-l", 1290, 485, "Depends on others"), 1, -0.65, "fade"),
])
F(k, "b", 2, 6, [
  (van("sxb-v", 120, 620, 560), 2, 0.2, "rise"), (WC("sxb-w", 720, skin=1, shirt="light", hair="#C9CDD6"), 2, 0.4, "rise"),
  (P("sxb-d", 1000, skin=2, role="driver", facing="left"), 2, 0.6, "rise"),
  (icon("sxb-i1", 1200, 260, "lift", 90), 3, -0.2, "pop"), (pill("sxb-l1", 1310, 275, "Position the wheelchair"), 3, -0.25, "fade"),
  (icon("sxb-i2", 1200, 380, "belt", 90), 3, -0.5, "pop"), (pill("sxb-l2", 1310, 395, "Help with the seat belt"), 3, -0.55, "fade"),
  (icon("sxb-i3", 1200, 500, "hand", 90), 3, -0.75, "pop"), (pill("sxb-l3", 1310, 515, "Support while boarding"), 3, -0.8, "fade"),
  ("dim", "#sxb-i1, #sxb-l1, #sxb-i2, #sxb-l2, #sxb-i3, #sxb-l3", 4, 0),
  (pillc("sxb-l4", 1460, 650, "Within authorized duties", 470), 4, 0.4, "fade"),
  (badge("sxb-ch", 900, 330, "chat", 96), 5, 0.4, "pop"),
  (pillc("sxb-l5", 960, 160, "Explain, respect space, minimal contact"), 5, -0.4, "fade"),
])
F(k, "c", 6, None, [
  (WC("sxc-w", 500, skin=4, shirt="teal"), 6, 0.2, "rise"), (P("sxc-d", 800, skin=1, role="driver", facing="left"), 6, 0.2, "rise"),
  (badge("sxc-ch", 600, 380, "chat", 90), 6, 0.9, "pop"),
  (icon("sxc-n1", 1100, 300, "eye", 100), 7, 0.3, "pop"), (strike("sxc-x1", 1090, 290, 120), 7, 0.9, "pop"),
  (pill("sxc-l1", 1230, 318, "No demonstrations or photos"), 7, 0.5, "fade"),
  (badge("sxc-ph", 1100, 440, "phone", 100), 8, 0.3, "pop"), (pill("sxc-l2", 1230, 458, "Emergency: get help"), 8, 0.5, "fade"),
  (icon("sxc-r", 1100, 580, "doc", 100), 9, 0.6, "pop"), (pill("sxc-l3", 1230, 598, "Report, don't investigate"), 9, 1.0, "fade"),
])

# ---------------- Neglect ----------------
k = "ng"
F(k, "a", 0, 3, [
  (term("nga-t", "Neglect", 160, 84), 0, 0.2, "fade"),
  (WC("nga-w", 300, skin=2, shirt="light", hair="#C9CDD6"), 0, -0.6, "rise"),
  *[(h, 1, -0.12 - 0.15*n, "pop") for n, h in enumerate(row("nga-i", [760, 960, 1160, 1360, 1560], 400, ["food", "med", "users", "eye", "cross"], 110))],
  (pillc("nga-l", 1160, 560, "Food, medication, hygiene, supervision, treatment"), 1, -0.85, "fade"),
  (icon("nga-a", 410, 380, "alert", 90, RED), 2, 0.4, "pop"),
])
F(k, "b", 3, 8, [
  (pillc("ngb-s", 960, 150, "Scenario", 220), 3, 0, "fade"),
  (van("ngb-v", 120, 620, 560), 3, 0.4, "drive"), ("drive", "#ngb-v", 3, 0.4),
  (bld("ngb-b", 1380, 380, "DIALYSIS", "clinic"), 4, 0.6, "rise"),
  (WC("ngb-w", 760, skin=0, shirt="teal"), 4, 1.2, "rise"), (P("ngb-d", 1050, skin=3, role="driver", facing="left"), 3, 1.6, "rise"),
  (icon("ngb-f", 860, 340, "food", 90), 5, 0.6, "pop"), (strike("ngb-x", 850, 330, 110), 5, 1.2, "pop"),
  (icon("ngb-u", 980, 340, "users", 90), 5, -0.5, "pop"), (strike("ngb-x2", 970, 330, 110), 5, -0.6, "pop"),
  ])
F(k, "c", 8, 12, [
  (van("ngc-v", 120, 620, 560), 8, 0.1, "rise"), (WC("ngc-w", 760, skin=4, shirt="light"), 8, 0.3, "rise"),
  (P("ngc-d", 1040, skin=1, role="driver", facing="left"), 8, 0.5, "rise"),
  (hse("ngc-h", 1360, 400), 8, 0.7, "rise"), (icon("ngc-q", 1510, 330, "alert", 80, RED), 8, -0.5, "pop"),
  (pillc("ngc-l1", 960, 160, "Follow the handoff procedure"), 9, 0.3, "fade"),
  (badge("ngc-ph", 1150, 350, "phone", 96), 10, 0.8, "pop"), (pillc("ngc-l2", 960, 250, "Contact Dispatch"), 10, 1.0, "fade"),
  ("hide", "#ngc-l2", 11, 0), (pillc("ngc-l3", 960, 250, "Never leave a passenger unsafe", None, True), 11, 0.2, "fade"),
])
F(k, "d", 12, None, [
  *[(h, 12, -0.25 - 0.2*n, "pop") for n, h in enumerate(row("ngd-i", [460, 960, 1460], 300, ["clock", "van", "users"], 120))],
  (pillc("ngd-l1", 460, 460, "Missed appointment"), 12, -0.3, "fade"), (pillc("ngd-l2", 960, 460, "Late pickup"), 12, -0.5, "fade"),
  (pillc("ngd-l3", 1460, 460, "Unsuccessful handoff"), 12, -0.7, "fade"),
  (doc("ngd-in", 470, 580, 160, "INTERNAL", 3), 13, 0.3, "pop"), (pill("ngd-l4", 650, 640, "Report internally"), 13, 0.5, "fade"),
  (doc("ngd-ex", 1040, 580, 160, "REPORT", 3), 14, -0.4, "pop"), (pill("ngd-l5", 1220, 640, "Plus external, if suspected", cls="red"), 14, -0.45, "fade"),
], floor=False)

# ---------------- Self-neglect ----------------
k = "sn"
F(k, "a", 0, 5, [
  (P("sna-p", 520, skin=2, shirt="grey", hair="#C9CDD6"), 0, 0.3, "rise"), (hse("sna-h", 860, 380), 0, 0.6, "rise"),
  (term("sna-t", "Self-neglect", 160, 84), 1, 0, "fade"),
  (icon("sna-i1", 1320, 330, "cross", 90, RED), 2, 0.5, "pop"), (pill("sna-l1", 1430, 345, "Untreated injuries"), 2, 0.6, "fade"),
  (icon("sna-i2", 1320, 460, "food", 90, RED), 3, 0.5, "pop"), (pill("sna-l2", 1430, 475, "Can't obtain food"), 3, 0.6, "fade"),
  (icon("sna-i3", 1320, 590, "hand", 90, RED), 3, -0.6, "pop"), (pill("sna-l3", 1430, 605, "Can't seek help"), 3, -0.65, "fade"),
  (pillc("sna-l4", 960, 280, "May warrant a report to APS", None, True), 4, 0.3, "fade"), ("hide", "#sna-t", 4, 0),
])
F(k, "b", 5, None, [
  (pillc("snb-t", 960, 160, "Safety concern, or lifestyle choice?"), 5, 0.2, "fade"),
  *[(h, 6, -0.12 - 0.22*n, "pop") for n, h in enumerate(row("snb-i", [480, 960, 1440], 320, ["house", "users", "flag"], 120))],
  (pillc("snb-l1", 480, 480, "A cluttered home"), 6, -0.15, "fade"), (pillc("snb-l2", 960, 480, "Inexpensive clothing"), 6, -0.37, "fade"),
  (pillc("snb-l3", 1440, 480, "Living independently"), 6, -0.59, "fade"),
  (pillc("snb-l4", 960, 620, "Not automatically neglect", None, False, "green"), 6, -0.85, "fade"),
  (pillc("snb-l5", 960, 740, "Look at actual circumstances and risk"), 7, 0.4, "fade"),
], floor=False)

# ---------------- Abandonment, isolation, abduction ----------------
k = "ab"
F(k, "a", 0, 4, [
  (pillc("aba-ca", 960, 150, "California", 280), 0, 0.2, "fade"),
  *[(h, 0, -0.35 - 0.2*n, "pop") for n, h in enumerate(row("aba-i", [480, 960, 1440], 320, ["users", "lock", "van"], 130))],
  (pillc("aba-l1", 480, 490, "Abandonment"), 1, 0.2, "fade"), (pillc("aba-l2", 960, 490, "Isolation"), 2, 0.2, "fade"),
  (pillc("aba-l3", 1440, 490, "Abduction"), 3, 0.2, "fade"),
  ("dim", "#aba-i1, #aba-i2, #aba-l2, #aba-l3", 1, 0), ("lit", "#aba-i1, #aba-l2", 2, 0), ("dim", "#aba-i0, #aba-l1", 2, 0),
  ("lit", "#aba-i2, #aba-l3", 3, 0), ("dim", "#aba-i1, #aba-l2", 3, 0),
  (pillc("aba-l4", 960, 650, "Deserting someone who depends on care"), 1, 0.5, "fade"), ("hide", "#aba-l4", 2, 0),
  (pillc("aba-l5", 960, 650, "Preventing contact or visitors"), 2, 0.5, "fade"), ("hide", "#aba-l5", 3, 0),
  (pillc("aba-l6", 960, 650, "Unlawfully taken or kept outside California"), 3, 0.5, "fade"),
], floor=False)
F(k, "b", 4, None, [
  (van("abb-v", 60, 650, 480), 4, 0.2, "rise"), (WC("abb-w", 600, skin=3, shirt="teal"), 4, 0.4, "rise"),
  (P("abb-d", 860, skin=0, role="driver", facing="left"), 4, 0.6, "rise"),
  (badge("abb-ch", 680, 360, "chat", 90), 5, 0.6, "pop"), (icon("abb-ph", 1120, 300, "phone", 90), 5, -0.5, "pop"),
  (strike("abb-x", 1110, 290, 110), 5, -0.6, "pop"), (pill("abb-l1", 1230, 315, "Kept from family, providers"), 5, -0.65, "fade"),
  (doc("abb-doc", 1120, 440, 150, "NOTES", 3), 6, 0.6, "pop"), (pill("abb-l2", 1300, 500, "Document, then report"), 6, 1.0, "fade"),
  (pillc("abb-l3", 960, 170, "Don't confront the person", None, True), 7, 0.4, "fade"),
])

# ---------------- Financial ----------------
k = "fn"
F(k, "a", 0, 3, [
  (term("fna-t", "Financial exploitation", 160, 80), 0, 0.2, "fade"),
  *[(h, 0, -0.4 - 0.18*n, "pop") for n, h in enumerate(row("fna-i", [560, 960, 1360], 300, ["card", "house", "doc"], 120))],
  ("hide", "#fna-i0, #fna-i1, #fna-i2", 1, 0),
  (WC("fna-w", 420, skin=1, shirt="light", hair="#C9CDD6"), 1, 0.2, "rise"), (P("fna-d", 700, skin=4, role="driver", facing="left"), 1, 0.4, "rise"),
  (badge("fna-ch", 500, 380, "chat", 90), 1, 1.0, "pop"),
  (icon("fna-c1", 1100, 340, "card", 90, RED), 1, -0.5, "pop"), (pill("fna-l1", 1210, 355, "Withdrawals without permission"), 1, -0.55, "fade"),
  (icon("fna-c2", 1100, 470, "doc", 90, RED), 1, -0.85, "pop"), (pill("fna-l2", 1210, 485, "Forced to hand over benefits"), 1, -0.9, "fade"),
  (icon("fna-c3", 1100, 600, "lock", 90, RED), 2, 0.6, "pop"), (pill("fna-l3", 1210, 615, "Denied access to essentials"), 2, 0.7, "fade"),
])
F(k, "b", 3, 6, [
  (van("fnb-v", 120, 620, 560), 3, 0.2, "rise"), (P("fnb-d", 760, skin=2, role="driver"), 3, 0.4, "rise"),
  (pillc("fnb-l0", 960, 160, "Gifts, transactions and passenger property"), 4, 0.3, "fade"),
  (icon("fnb-c", 1300, 400, "card", 130), 5, 0.3, "pop"), (strike("fnb-x", 1295, 395, 140), 5, 1.0, "pop"),
  (pillc("fnb-l1", 1365, 580, "Never use a passenger's card or data"), 5, 1.3, "fade"),
])
F(k, "c", 6, None, [
  (pillc("fnc-l1", 960, 170, "Same attention as physical harm"), 6, 0.6, "fade"),
  *[(h, 6, -0.4 - 0.12*n, "pop") for n, h in enumerate(row("fnc-i", [480, 800, 1120, 1440], 380, ["food", "med", "house", "users"], 120))],
  (pillc("fnc-l2", 960, 560, "Food, medication, housing, necessities"), 6, -0.85, "fade"),
], floor=False)

# ---------------- Restraint ----------------
k = "rs"
F(k, "a", 0, 3, [
  (term("rsa-t", "Securement, not restraint", 150, 76), 0, 0.3, "fade"),
  (van("rsa-v", 120, 620, 560), 0, -0.4, "rise"), (WC("rsa-w", 760, skin=0, shirt="teal"), 0, -0.5, "rise"),
  (icon("rsa-b", 1120, 400, "belt", 110), 1, 0.4, "pop"), (pill("rsa-l1", 1250, 420, "Approved procedures only"), 1, 0.7, "fade"),
  (badge("rsa-ok", 1120, 560, "check", 110), 2, 0.3, "pop"), (pill("rsa-l2", 1250, 580, "Protects passengers in transit", cls="green"), 2, 0.5, "fade"),
])
F(k, "b", 3, 5, [
  (icon("rsb-i1", 560, 330, "alert", 130, RED), 3, 0.4, "pop"), (strike("rsb-x1", 555, 325, 140), 3, 1.0, "pop"),
  (pillc("rsb-l1", 625, 520, "Never as punishment"), 3, 1.2, "fade"),
  (icon("rsb-i2", 1230, 330, "belt", 130, RED), 3, -0.5, "pop"), (strike("rsb-x2", 1225, 325, 140), 3, -0.55, "pop"),
  (pillc("rsb-l2", 1295, 520, "Never for convenience"), 3, -0.6, "fade"),
  (pillc("rsb-l3", 960, 680, "No unauthorized restraints to control behavior", None, True), 4, 0.6, "fade"),
], floor=False)
F(k, "c", 5, None, [
  (P("rsc-d", 360, skin=3, role="driver"), 5, 0.2, "rise"),
  (icon("rsc-i1", 760, 300, "doc", 100), 5, 0.4, "pop"), (pill("rsc-l1", 880, 318, "Follow your training"), 5, 0.5, "fade"),
  (badge("rsc-i2", 760, 440, "phone", 100), 5, -0.5, "pop"), (pill("rsc-l2", 880, 458, "Contact Dispatch or 911"), 5, -0.55, "fade"),
  (icon("rsc-i3", 760, 580, "alert", 100, RED), 6, 0.3, "pop"), (pill("rsc-l3", 880, 598, "Escalate suspected misuse", cls="red"), 6, 0.5, "fade"),
])

# ---------------- Child abuse ----------------
k = "ch"
F(k, "a", 0, 4, [
  (bld("cha-s", 1300, 400, "SCHOOL", "school"), 0, 0.2, "rise"), (van("cha-v", 120, 620, 560), 0, 0.2, "drive"), ("drive", "#cha-v", 0, 0.2),
  (KID("cha-k1", 800, skin=4, shirt="red", hair="#2A1C14"), 0, 1.2, "rise"), (KID("cha-k2", 980, skin=1, shirt="teal", hair="#5A3A22"), 0, 1.5, "rise"),
  (pillc("cha-l1", 960, 160, "Physical, sexual, exploitation or neglect", None, True), 1, 0.3, "fade"),
  ("hide", "#cha-l1", 2, 0), (badge("cha-c", 860, 470, "chat", 80), 2, 0.3, "pop"),
  (pillc("cha-l2", 960, 160, "Some say it directly; some can't"), 3, 0.2, "fade"),
])
F(k, "b", 4, 8, [
  (KID("chb-k", 700, skin=2, shirt="green", hair="#3B2A20"), 4, 0.2, "rise"), (hse("chb-h", 1280, 380), 4, 0.5, "rise"),
  (icon("chb-a", 760, 460, "alert", 80, RED), 4, -0.5, "pop"),
  (badge("chb-ch", 880, 470, "chat", 80), 5, 0.4, "pop"), (pillc("chb-l1", 960, 160, "Hurt, or afraid to go home"), 5, 0.6, "fade"),
  (icon("chb-l", 990, 470, "lock", 80, RED), 6, 0.6, "pop"), (pillc("chb-l2", 960, 260, "Asked to keep a secret"), 6, 0.8, "fade"),
  (badge("chb-ok", 560, 370, "check", 90), 7, 0.2, "pop"),
])
F(k, "c", 8, 11, [
  (van("chc-v", 120, 620, 560), 8, 0.2, "rise"), (P("chc-d", 760, skin=0, role="driver"), 8, 0.3, "rise"),
  (KID("chc-k", 1000, skin=3, shirt="red", hair="#2A1C14", facing="left"), 8, 0.4, "rise"),
  (pillc("chc-t", 960, 160, "Professional boundaries", 460), 8, 0.8, "fade"),
  (icon("chc-i1", 1250, 300, "chat", 90, RED), 9, 0.2, "pop"), (pill("chc-l1", 1360, 315, "No personal messaging"), 9, 0.3, "fade"),
  (icon("chc-i2", 1250, 430, "alert", 90, RED), 9, -0.45, "pop"), (pill("chc-l2", 1360, 445, "No inappropriate talk"), 9, -0.5, "fade"),
  (icon("chc-i3", 1250, 560, "hand", 90, RED), 9, -0.75, "pop"), (pill("chc-l3", 1360, 575, "No unnecessary contact"), 9, -0.8, "fade"),
  (pillc("chc-l4", 1500, 690, "Follow provider rules", 420), 10, 0.3, "fade"),
])
F(k, "d", 11, None, [
  (P("chd-d", 400, skin=2, role="driver"), 11, 0.2, "rise"), (badge("chd-ph", 640, 380, "phone", 100), 11, 0.8, "pop"),
  (doc("chd-r", 780, 450, 180, "REPORT", 3), 11, 1.4, "pop"),
  (P("chd-p1", 1120, skin=4, shirt="grey"), 12, 0.3, "rise"), (bld("chd-s", 1350, 340, "SCHOOL", "school"), 12, 0.6, "rise"),
  (pillc("chd-l", 1360, 200, "Don't assume it's handled", None, True), 12, 1.2, "fade"),
])

# ---------------- Warning signs ----------------
k = "ws"
F(k, "a", 0, 3, [
  (term("wsa-t0", "Many possible warning signs", 170, 72), 0, 0.2, "fade"), ("hide", "#wsa-t0", 2, -0.01),
  (term("wsa-t", "No single sign", 170, 84), 2, 0.2, "fade"),
  *[(h, 1, -0.12 - 0.3*n, "pop") for n, h in enumerate(row("wsa-i", [520, 960, 1400], 380, ["cross", "users", "chat"], 130))],
  (pillc("wsa-l1", 520, 560, "Physical signs"), 1, -0.15, "fade"), (pillc("wsa-l2", 960, 560, "Changes in behavior"), 1, -0.45, "fade"),
  (pillc("wsa-l3", 1400, 560, "Statements"), 1, -0.75, "fade"),
], floor=False)
F(k, "b", 3, 7, [
  (P("wsb-1", 300, skin=1, shirt="green"), 3, 0.2, "rise"), (badge("wsb-c1", 350, 330, "chat", 80), 3, 0.6, "pop"),
  (WC("wsb-2", 640, skin=2, shirt="light", hair="#C9CDD6"), 4, 0.2, "rise"), (icon("wsb-c2", 720, 400, "alert", 80, RED), 4, 0.8, "pop"),
  (P("wsb-3", 1060, skin=4, shirt="teal"), 5, 0.2, "rise"), (P("wsb-4", 1260, skin=3, shirt="grey", facing="left"), 5, 0.4, "rise"),
  ])
F(k, "c", 7, None, [
  (P("wsc-d", 360, skin=0, role="driver"), 7, 0.2, "rise"),
  (pillc("wsc-l0", 960, 170, "Focus on the information you have"), 7, 0.5, "fade"),
  (icon("wsc-i1", 760, 330, "doc", 100), 8, 0.2, "pop"), (pill("wsc-l1", 880, 348, "Document what happened"), 8, 0.3, "fade"),
  (icon("wsc-i2", 760, 470, "alert", 100), 8, -0.45, "pop"), (pill("wsc-l2", 880, 488, "No unsupported conclusions"), 8, -0.5, "fade"),
  (badge("wsc-i3", 760, 610, "phone", 100), 8, -0.8, "pop"), (pill("wsc-l3", 880, 628, "Follow reporting requirements"), 8, -0.85, "fade"),
  (pillc("wsc-l4", 1300, 760, "The agency decides the outcome", None, False, "green"), 9, 0.4, "fade"),
])
