import sys; sys.path.insert(0, ".")
from script_units import para, sentences
VID = "v1"; KICK = "SAMPLE"; MODTITLE = "A Friendly Pickup"; NEXT = ("END OF SAMPLE", "Thanks for watching")
SCENES = [("title", "", sentences(para(3))), ("card", "Sample", []),
          ("s1", "The pickup", sentences(para(5))), ("s2", "A good start", sentences(para(7))), ("s3", "Confirming the pickup", sentences(para(9))),
          ("s4", "Conversation", [para(11)]), ("s5", "Reference", [para(13)]), ("end", "", [])]
def CRUMB(k): return "SAMPLE · STORY STYLE"
CODE = ["videos/common.py", "videos/v1_scenes.py"]
