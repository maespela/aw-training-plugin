import sys; sys.path.insert(0, ".")
from script_units import para, sentences
VID = "v2"
KICK = "MODULE 2"; MODTITLE = "Recognizing Abuse,<br>Neglect and Exploitation"
NEXT = ("NEXT: MODULE 3", "Responding to Disclosures<br>and Making a Report")
def S(*r): return sentences(para(*[n for n in r]))
SCENES = [
 ("card", "", []),
 ("p",  "Understanding vulnerable populations", S(148,150,152,154,156,158,160,162)),
 ("ph", "Physical abuse", S(168,170,172,174,176,178,180,182,184,186,188,190)),
 ("em", "Emotional and psychological abuse", S(196,198,200,202,204,206,208,210,212)),
 ("sx", "Sexual abuse", S(218,220,222,224,226,228,230,232,234)),
 ("ng", "Neglect", S(240,242,244,246,248,250,252,254,256,258,260,262,264,266)),
 ("sn", "Self-neglect", S(272,274,276,278,280,282,284,286)),
 ("ab", "Abandonment, isolation and abduction", S(292,294,296,298,300,302,304,306)),
 ("fn", "Financial abuse and exploitation", S(312,314,316,318,320,322,324,326)),
 ("rs", "Improper restraint and mistreatment", S(332,334,336,338,340,342,344)),
 ("ch", "Recognizing child abuse and neglect", S(350,352,354,356,358,360,362,364,366,368,370)),
 ("ws", "Warning signs without assumptions", S(376,378,380,382,384,386,388,390)),
 ("end", "", []),
]
def CRUMB(k): return "MODULE 2 · MANDATED REPORTING"
CODE = ["videos/common.py", "videos/v2_scenes.py"]
