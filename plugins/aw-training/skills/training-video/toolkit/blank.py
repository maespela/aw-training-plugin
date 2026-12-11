import sys,glob
from PIL import Image, ImageStat
vid=sys.argv[1]
for f in sorted(glob.glob(f"snaps/{vid}_*_*.png")):
    im=Image.open(f).convert("L").crop((0,110,1920,1000))
    s=ImageStat.Stat(im).stddev[0]
    dark=sum(1 for p in im.resize((192,89)).getdata() if p<150)
    if dark<40: print(f, round(s,1), dark)
