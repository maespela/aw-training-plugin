# Reads narration verbatim from the master script named in course_config.py.
import re
from course_config import MASTER_SCRIPT, WPM, GAP
L = open(MASTER_SCRIPT, encoding="utf-8").read().split("\n")
def para(*nums): return " ".join(L[n-1].strip() for n in nums)
def sentences(t): return [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z“])', t) if s]
def est(s):
    if s.startswith('<<hold'): return float(s.split(':')[1].rstrip('>'))
    return len(s.split()) / WPM * 60
