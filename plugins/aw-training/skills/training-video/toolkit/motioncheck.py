"""How much of a finished video sits still.   Usage: python3 motioncheck.py out/v1_final.mp4 [limit_seconds]
Compares small greyscale frames four times a second. Aim for under 15% nearly still, and no still stretch over 3 s outside reference cards."""
import subprocess, sys
f = sys.argv[1]; LIM = float(sys.argv[2]) if len(sys.argv) > 2 else 2
d = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=4,scale=160:90,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
n = 160*90; F = [d[i:i+n] for i in range(0, len(d) - n + 1, n)]
m = [sum(abs(a - b) > 10 for a, b in zip(x, y))/n*100 for x, y in zip(F, F[1:])]; run = 0
for i, v in enumerate(m + [99]):
    if v < .15: run += 1
    else:
        if run/4 >= LIM: print(f"still {(i-run)/4:.1f}-{i/4:.1f}s ({run/4:.1f}s)")
        run = 0
print(f"nearly still {100*sum(v < .15 for v in m)/max(len(m), 1):.0f}% of the time")
