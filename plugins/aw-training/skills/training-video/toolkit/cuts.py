"""Sentences removed from narration as redundant (bridges, restatements, recaps, signposts).
Indices stay in the scene lists so scene code keeps its references; a cut sentence takes no time.
Format: CUTS = {"v1": {"scene_key": [sentence indices]}}.  See examples/mandated-reporter/cuts.py."""
CUTS = {}
# on-screen reading holds, trimmed (seconds): {"v3": {("scene_key", index): seconds}}
HOLDS = {}
def is_cut(vid, key, i): return i in CUTS.get(vid, {}).get(key, [])
