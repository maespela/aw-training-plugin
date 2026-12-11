import sys; sys.path.insert(0, ".")
from script_units import para, sentences
VID = "v1"
KICK = "MODULE 1"; MODTITLE = "Understanding<br>Mandated Reporting"
NEXT = ("NEXT: MODULE 2", "Recognizing Abuse,<br>Neglect and Exploitation")
SCENES = [
 ("title", "", sentences(para(30))),
 ("o1",    "Welcome",                    sentences(para(32,34,36,38,40,42,44))),
 ("card",  "Module 1",                   []),
 ("m1s1",  "What is a mandated reporter?", sentences(para(50,52,54,56,58,60,62,64,66,68))),
 ("m1s2",  "Reasonable suspicion",       sentences(para(74,76,78,80,82,84,86,88,90,92))),
 ("m1s3",  "Federal requirements and passenger rights", sentences(para(98,100,102,104,106,108,110,112,114))),
 ("end",   "",            []),
]
def CRUMB(k): return "MANDATED REPORTING · AMERICA WEST TRAINING" if k == "o1" else "MODULE 1 · MANDATED REPORTING"
CODE = ["videos/common.py", "videos/v1_o1.py", "videos/v1_m1.py"]
