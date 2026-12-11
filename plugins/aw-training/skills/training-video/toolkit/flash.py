"""Find elements that appear and disappear (or frames that open and close) within LIM seconds: signs of a cut sentence's visual collapsing."""
import re, sys, json
vid = sys.argv[1]; LIM = float(sys.argv[2]) if len(sys.argv) > 2 else 1.2
s = open(f"comp_{vid}/index.html").read()
ev = {}
for m in re.finditer(r'tl\.(?:to|fromTo)\("([^"]+)",(\{[^}]*\})?,?\{([^}]*)\},([\d.]+)\);', s):
    sels, props, at = m.group(1), m.group(3), float(m.group(4))
    o = re.search(r'opacity:([\d.]+)', props)
    if not o: continue
    for sel in sels.split(","):
        ev.setdefault(sel.strip(), []).append((at, float(o.group(1))))
tm = json.load(open(f"timing_{vid}.json"))
def where(t):
    for k, (a, b) in tm["windows"].items():
        if a <= t < b: return k
bad = 0
for sel, e in ev.items():
    e.sort()
    for (t0, o0), (t1, o1) in zip(e, e[1:]):
        if o0 >= 0.9 and o1 <= 0.3 and t1 - t0 < LIM:
            print(f"{sel:28s} up {t0:7.2f} down {t1:7.2f} ({t1-t0:.2f}s) in {where(t0)}"); bad += 1
print(vid, bad, "flashes")
