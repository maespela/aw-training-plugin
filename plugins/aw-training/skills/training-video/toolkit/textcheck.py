"""Finds words that touch other words or figures, or leave the safe area, in a story-style build.   Usage: python3 textcheck.py v1
Looks four times a second and measures only what is visible: masked words, wipes and hidden parents are ignored.
Uses the browser HyperFrames downloads on its first render (or HYPERFRAMES_BROWSER_PATH)."""
import glob, html, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
vid = sys.argv[1]; page = open(f"comp_{vid}/index.html", encoding="utf-8").read(); total = json.load(open(f"timing_{vid}.json"))["total"]
exe = os.environ.get("HYPERFRAMES_BROWSER_PATH") or next((p for p in sorted(glob.glob(os.path.expanduser("~/.cache/hyperframes/chrome/**/chrome-headless-shell*"), recursive=True), reverse=True) if os.path.isfile(p) and os.access(p, os.X_OK)), None)
if not exe: sys.exit("No browser found. Render once with HyperFrames first, or set HYPERFRAMES_BROWSER_PATH.")
JS = r"""
// measures only words that are really visible: inside their mask, their layer's wipe, and every parent's opacity
const op=e=>{let o=1;for(;e&&e.nodeType===1;e=e.parentElement)o*=+getComputedStyle(e).opacity;return o};
const cut=(r,m)=>[Math.max(r[0],m[0]),Math.max(r[1],m[1]),Math.min(r[2],m[2]),Math.min(r[3],m[3])], R=e=>{const b=e.getBoundingClientRect();return[b.left,b.top,b.right,b.bottom]};
const wipe=l=>{const m=/inset\(([^)]*)\)/.exec(getComputedStyle(l).clipPath);if(!m)return[0,0,1920,1080];const p=m[1].split(' ').map(parseFloat);return[1920*(p.length>3?p[3]:(p[1]||0))/100,0,1920,1080]};
const out=[];
for(let t=T0;t<T1;t+=.25){tl.seek(t,false);const f={t,x:[]};
 const Ls=[...document.querySelectorAll('.layer')].filter(l=>op(l)>.05);
 Ls.forEach((l,li)=>{const w=wipe(l);
  l.querySelectorAll('[data-atom]').forEach((a,ai)=>{const o=op(a);if(o<.12)return;let ws=[...a.querySelectorAll('.w')],rs=[];
   if(ws.length)rs=ws.map(m=>{const c=cut(R(m.firstChild),R(m));const full=R(m);return (c[3]-c[1])>.55*(full[3]-full[1])?c:null}).filter(Boolean);
   const g=document.createTreeWalker(a,4);let n;while(n=g.nextNode()){if(n.parentElement.closest('.w')||!n.data.trim())continue;const q=document.createRange();q.selectNodeContents(n);rs.push(...[...q.getClientRects()].map(b=>[b.left,b.top,b.right,b.bottom]))}
   rs=rs.map(r=>cut(r,w)).filter(r=>r[2]-r[0]>3&&r[3]-r[1]>3);
   rs.forEach(r=>f.x.push({l:l.id,a:ai,k:'text',s:a.textContent.slice(0,34),r}))});
  l.querySelectorAll('svg.k,[data-fig],.logo').forEach(a=>{if(op(a)<.12)return;const r=cut(R(a),w);if(r[2]-r[0]>4&&r[3]-r[1]>4)f.x.push({l:l.id,a:a.id||'logo',k:'fig',s:a.id||'logo',r})})});
 out.push(f)}
const d=document.createElement('pre');d.id='AUD';d.textContent=JSON.stringify(out);document.body.appendChild(d);
"""
key = f'window.__timelines["{vid}"]=tl;'; assert key in page
def part(n, a, b):
    p = f"comp_{vid}/_check{n}.html"; open(p, "w", encoding="utf-8").write(page.replace(key, key + "document.fonts.ready.then(()=>{" + JS.replace("T0", str(a)).replace("T1", str(b)) + "});"))
    try: s = subprocess.run([exe, "--allow-file-access-from-files", "--window-size=1920,1080", "--virtual-time-budget=8000", "--dump-dom", "file://" + os.path.abspath(p)], capture_output=True, text=True).stdout
    finally: os.remove(p)
    m = re.search(r'<pre id="AUD">(.*?)</pre>', s, re.S)
    if not m: sys.exit(f"The page could not be measured between {a} and {b} s.")
    return json.loads(html.unescape(m.group(1)))
cuts = [round(i*60, 2) for i in range(int(total // 60) + 1)] + [total]
with ThreadPoolExecutor(3) as ex: F = [f for r in ex.map(lambda i: part(i, cuts[i], cuts[i+1]), range(len(cuts) - 1)) for f in r]
H, E = {}, {}
for f in F:
    x = f["x"]
    for i, a in enumerate(x):
        if a["k"] == "text" and (a["r"][0] < 60 or a["r"][2] > 1860 or a["r"][3] > 950): E.setdefault((a["l"], a["s"]), []).append(f["t"])
        for b in x[i+1:]:
            if a["l"] != b["l"] or "text" not in (a["k"], b["k"]) or (a["k"] == b["k"] and a["a"] == b["a"]): continue
            w = min(a["r"][2], b["r"][2]) - max(a["r"][0], b["r"][0]); h = min(a["r"][3], b["r"][3]) - max(a["r"][1], b["r"][1])
            if w > 4 and h > (10 if a["k"] == b["k"] else 4): H.setdefault((a["l"], a["s"], b["s"]), []).append(f["t"])
for (l, p, q), t in H.items(): print(f"OVERLAP {t[0]:.2f}-{t[-1]:.2f}s in {l}: {p!r} and {q!r}")
for (l, p), t in E.items(): print(f"OUTSIDE SAFE AREA {t[0]:.2f}-{t[-1]:.2f}s in {l}: {p!r}")
print(f"{len(F)} moments, {sum(len(f['x']) for f in F)} items: {len(H)} overlaps, {len(E)} outside the safe area")
print("Look at each one: a figure's box includes empty space (above a roof, beside a raised arm), so a hit is not always visible.")
