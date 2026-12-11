"""Find stretches where narration is playing but nothing on screen changes for > LIM seconds."""
import json,re,sys
vid=sys.argv[1]; LIM=float(sys.argv[2]) if len(sys.argv)>2 else 6
s=open(f'comp_{vid}/index.html').read()
ev=sorted({round(float(x),2) for x in re.findall(r',\s*([\d.]+)\);',s) if float(x)>0})
tm=json.load(open(f'timing_{vid}.json'))
win=tm['windows']
def where(t):
    for k,(a,b) in win.items():
        if a<=t<b: return k
out=[]
for a,b in zip(ev,ev[1:]):
    if b-a>LIM and where(a) not in ('card','end','title'):
        # which sentences are spoken in the gap
        k=where(a); cs=tm['cues'][k]; idx=[i for i,c in enumerate(cs) if a-0.5<=c<b]
        out.append((round(b-a,1),a,b,k,idx))
for g in sorted(out,reverse=True): print(f"{g[0]:5.1f}s still  {g[1]:7.1f}-{g[2]:7.1f}  {g[3]} sentences {g[4]}")
print(len(out),'gaps over',LIM,'s')
