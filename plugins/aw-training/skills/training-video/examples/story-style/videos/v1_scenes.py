# One scene per layout. Everything hangs off C(k, i) / T(k, i, off) from videos/common.py, so real audio re-times it.
K = "SAMPLE · STORY STYLE"

# ---- 1. One continuous drive. The world is wider than the screen; the camera follows the van.
k = "s1"; a, z = win[k]; W = 4200
road_trees = [(120, 1.1), (330, .8), (1300, 1.2), (1720, .9), (2100, 1.2), (2500, .9), (2900, 1.1), (3300, .8), (3700, 1.2)]
SHOT(k, a, z, f'<div class="fill" style="background:{SKY};overflow:hidden"><div id="{k}-cam" class="fill">{scenery(k, W, a, z, "town", 800, road_trees, cl=9)}{house("s1-h", 470, 383, 480)}{road(W)}{van("s1-v", 1040, 668, 560)}</div></div>'
     + kicker(K, 96) + logo(96) + heading("s1-t", "The pickup", a, 150, 96, 1200))
tl('tl.set("#s1-v",{x:-1500},0);'); drive("s1-v", a, 0, 1500, 2.0, "power2.out")
go = C(k, 1); drive("s1-v", go, 1700, 1700, z - go + .3, "power2.in"); cam(k, go, "x:-1800", z - go + .3, "power2.in")

# ---- 2. Points, one at a time, acted out beside the text.
k = "s2"; a, z = win[k]; t = [C(k, 0) + .3, C(k, 1) - .1, C(k, 2) - .1]
SHOT(k, a, z, stage(k, scenery(k, 1500, a, z, "town", 830, [(60, 1.1), (900, .9), (1100, 1.2)]) + rider("s2-p", 130, shirt="teal") + actor("s2-d", 640, skin=3, role="driver", facing="left") + over(tick("s2-ok", 640, 230, t[2] + 1.0, 56)))
     + kicker(K) + logo() + heading("s2-t", "A good start", a) + story("s2p", [("users", "Say hello"), ("hand", "Ask before|helping"), ("doc", "Check that|everyone is|ready")], t, z, top=350, lines=[1, 2, 3]))
alive("s2-p", a, z, .3); alive("s2-d", a, z, .8); walk("s2-d", a, -560, 1.4, 560)
arm("s2-d", t[0] + .6, -120, -30, .5); loop("#s2-d-fore-r", t[0] + 1.15, t[0] + 2.4, "rotation:10,svgOrigin:'152 184'", .22); arm("s2-d", t[1] - .5, 0, 0, .4); talk("s2-d", t[0] + .5, 1.6)
arm("s2-d", t[1] + .3, -50, -50); talk("s2-d", t[1] + .2, 1.4); talk("s2-p", t[1] + 1.7, .7); nod("s2-p", t[1] + 1.6, 7, 2); arm("s2-d", t[2] - .2, 0, 0); nod("s2-d", t[2] + 1.2, 7, 2)

# ---- 3. A call travels to a building, which lights up when it arrives.
k = "s3"; a, z = win[k]; t1, t2 = C(k, 0) + .2, C(k, 1)
SHOT(k, a, z, stage(k, scenery(k, 1500, a, z, "town", 830, [(420, 1), (560, .8), (1120, 1.2)]) + office("s3-b", 640, 400, "DISPATCH", a + .5, 915, rows=4, lit=t2, z=z) + actor("s3-d", 120, skin=1, role="driver") + over(signal("s3-s", 310, 445, 840, 480, t1 + .9, 170, 3, .9, reps=1) + ring("s3-r", 840, 480, t2, 3, 150, NAVY) + tick("s3-ok", 840, 390, t2 + 1.2, 52)))
     + kicker(K) + logo() + heading("s3-t", "Confirming|the pickup", a, 176) + story("s3p", [("phone", "Call|Dispatch"), ("doc", "Time noted,|pickup confirmed")], [t1, t2], z, top=386, lines=[2, 2]))
alive("s3-d", a, z, .5); call("s3-d", t1); talk("s3-d", t1 + .8, 1.6); nod("s3-d", t2 + .6, 7, 2); hang_up("s3-d", t2 + 1.6)

# ---- 4 and 5. Reading holds.
CONVERSATION("s4", *win["s4"], K, [("Good morning! Are you my ride?", "Good morning! Yes, I am. May I help you to the van?"), ("Yes, please. Thank you for asking.", "You’re welcome. Let me know when you’re ready.")], worried=False)
REFERENCE("s5", *win["s5"], "Pickup|checklist", [("users", "Greeting", "Name and a smile"), ("hand", "Assistance", "Ask first"), ("phone", "Dispatch", "Pickup confirmed"), ("form", "Trip record", "Up to date")], "Sample only|Not for training use")
