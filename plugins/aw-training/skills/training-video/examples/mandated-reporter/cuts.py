"""Sentences removed from narration as redundant (bridges, restatements, recaps, signposts).
Indices stay in the script lists so scene code keeps its references; a cut sentence takes no time."""
CUTS = {
 "v1": {"m1s1": [0], "m1s2": [13], "m1s3": [6, 7]},
 "v2": {"p": [7], "ph": [3], "ng": [2, 3, 7], "ab": [4], "fn": [7], "ws": [0, 6]},
 "v3": {"ds": [5], "ag": [5, 6], "ca": [5, 8], "cc": [4], "ha": [1, 8], "hw": [0], "dl": [0, 4]},
 "v4": {"in": [0], "rm": [7], "cl": [6, 7], "al": [0], "rt": [1, 10]},
 "v5": {"hp": [1], "dc": [2], "cc": [0, 2]},
 "v6": {"si": [1, 4], "ca": [8], "iv": [8]},
}
# on-screen reading holds, trimmed (seconds): (key, index) -> new length
HOLDS = {
 "v3": {("ca", 17): 10, ("cc", 16): 9, ("ha", 13): 9, ("hc", 10): 8},
 "v4": {("rt", 11): 13},
 "v5": {("hp", 15): 9},
 "v6": {("ej", 11): 10, ("ca", 9): 9},
}
def is_cut(vid, key, i): return i in CUTS.get(vid, {}).get(key, [])
