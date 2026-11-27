"""
json_ basic.py - lists, then JSON (lists + dicts nested together)

Goal: read these without hesitating
    log[0]["exercise"]
    response.content[0].text
    data["sessions"][1]["sets"][0]["reps"]

Run: python json_basics.py
Each section prints a header so you can match output to code.
# ERROR DEMO lines are commented out: uncomment one at a time to see the error.
# TRY: lines are small changes for you to make.
"""

import json


def section(title):
    """Print a visible header so the terminal output is easy to read."""
    print()
    print("=" * 50)
    print(title)
    print("=" * 50)


section("1. What a list is: an ordered row of values")
# A list stores values IN ORDER. You look things up by POSITION (index),
# not by key. If you know C: like an array, but it can grow and shrink,
# and it can hold mixed types.
#
# Syntax: [value, value, ...]

reps = [12, 12, 10]
print(reps)
print(type(reps))       # <class 'list'>
print(len(reps))        # 3 (how many items)

empty = []
print(empty)

# dict vs list, in one line each:
#   dict: "give me the value named 'weight'" -> d["weight"]
#   list: "give me the 1st item" -> 1[0]

# TRY: make a list `weights` with three numbers and print its len().

weights = [5, 66, 7.7]
print(len(weights))

section("2. Indexing: counting stars at 0")
exercises = ["squat", "romanian-deadlift", "push-up"]

print(exercises[0])     # squat (first)
print(exercises[1])     # romanian-deadlift
print(exercises[-1])    # push (last - negative counts from the end)
print(exercises[-2])    #romanian-deadlist

# The index is a position, so it must be an int:
# ERROR DEMO: print(exercises[3])       # IndexError: only 0, 1, 2 exist
# ERROR DEMO: print(exercises["squat"]) # TypeError: lists use positions, not names

# Lists have no .get() - there's no safe "default" lookup.
# If you're not sure the index exists, check len() first:
i = 5
if i < len(exercises):
    print(exercises[i])
else: 
    print(f"no item at index {i}")

# TRY: print the last exercise two different ways.

print(len(exercises))

section("3. Changing a list: append, assign, remove")
log_reps = []
log_reps.append(12)     # add to the END - this is what save_log does to log
print(log_reps)
log_reps.append(10)
print(log_reps)
log_reps.append(8)
print(log_reps)         # [12, 10, 8]

log_reps[2] = 9         # replace by position (like d["key"] = value)
print(log_reps)         # [12, 10, 9]

last = log_reps.pop()
print(last, log_reps)
print(log_reps)

del log_reps[0]     # remove by position (same `del` as dicts: works on a place)
print(log_reps)     # [10]

# Membership test - same `in` as dicts, but here it checks VALUES:
print("squat" in exercises)     # True
print("dip" in exercises)       # False
# (for a dict, `in` checks KEYS)

section("4. Looping over a list")
for name in exercises:
    print(name)

# When you also need the position, use enumerate().
# It gives (index, value) pairs = same unpacking idea as dict.items().
for i, name in enumerate(exercises):
    print(i, name)

# Slicing: a piece of the list -> a NEW list. [start:stop], stop excluded.
print(exercises[0:2])   # ['squat', 'romanian-deadlift']
print(exercises[-2:])   # last two - handy for "show my last 2 workouts"

# TRY: use enumerate(exercises, start=1) so the numbering starts at 1
# like a menu

section("5. The key shape: a list OF dicts")
# This is exactly what your workouts.json holds.
# Outer: a list (ordered - first logged, first in line).
# Inner: dicts (each workout has NAMED fileds).

log = [
    {"date": "2026-11-19", "exercise": "romanian-deadlift", "sets":3, "reps": 12, "weight": 10},
    {"date": "2026-11-20", "exercise":"squat", "sets": 3, "reps": 10, "weight": 0},
]

# Read it LEFT TO RIGHT, one step at a time:
print(type(log))            # list -> so the next step is [number]
print(type(log[0]))         # dict -> so the next step is ["key"]
print(type(log[0]["exercise"]))     # str -> done
print(log[0]["exercise"])           # romanian-deadlift

print(log[-1]["weight"])            # last workout's weight -> 0 

# Loop: each `entry` is one dict.
for entry in log: 
    print(f'{entry["date"]}: {entry["exercise"]} {entry["sets"]}x{entry["reps"]} @ {entry["weight"]}kg')

# This is roughly what last_entry() does: walk backwards, find the match.

for entry in reversed(log):
    if entry["exercise"] == "romanian-deadlift":
        print("last RDL:", entry)
        break

# ERROR DEMO: print(log["exercise"])    # TypeError: log is a LIST, it needs [0] first
# ERROR DEMO: print(log[0][0])          # KeyError: 0 - log[0] is a DICT, it needs a key

# TRY: append a third workout dict to `log`, then print log[2]["exercise"].

log.append({"date": "2026-11-21", "exercise":"bicep-curl", "sets": 3, "reps": 13, "weight": 5})
print(log)
print(len(log))

section("6. JSON: text that looks like Python lists and dicts")
# JSON is a TEXT format for data. It's how programs swap data:
# your workouts.json file, and the Claude API's replies, are both JSON.
#
# Python's json module converts in two directions:
#   json.load(text)     -> Python objects  (s = string)
#   json.dumps(obj)     -> text
#
# JSON object   { }  <-> Python dict
# JSON array    [ ]  <-> Python list

text = '{"exercise": "squat", "reps": [12,10, 8], "done": true, "note": null}'
print(type(text))       # str - just characters, you can't do text ["reps"]
print(text)

data = json.loads(text)
print(type(data))
print(data)
print(data["reps"][0])      # 12

back = json.dumps(data)
print(type(back))
print(back)
back_indent_1 = json.dumps(data, indent = 1)
print(back_indent_1)
back_indent_2 = json.dumps(data, indent = 2)
print(back_indent_2) # same, but readable

# JSON is NOT Python. The differences that bite:
#   JSON    Python
#   true    True
#   false   False
#   null    None
#   "only"  'single quotes are NOT allowed in JSON'
#   keys must be strings

print(data["done"], data["note"])   # True None (converted for you)

# ERROR DEMO: json.loads("{'exercise': 'squat']")   # JSONDecoderError: single quotes
# ERROR DEMO: json.loads('{"done": True}')  # JSONDecoderError: True isn't JSON


section("7. The round-trip gotchas")
# Going Python -> JSON -> Python doesn't always give back the same thing.

d = {1: "one"}
again = json.loads(json.dumps(d))
print(again)        # {'1': 'one'} <- int key became a STRING
print(1 in again)   # False
print("1" in again) # True

t = {"sets": (3, 12)}
print(json.loads(json.dumps(t))) # {'sets": [3, 13]} <- tuple became a LIST

# Lesson: in data that goes to JSON, use string keys and lists. Your 
# workout entries already do this.

section("8. Files: json.load / json.dump (no s)")
# loads/dumps work on STRINGS. load/dump work on FILES.
# This uses practice.json so it never touches your real workouts.json.

with open("practice.json", "w", encoding="utf-8") as f:
    json.dump(log, f, indent = 2)
print("wrote practice.json - open it in VS code and look")

with open("practice.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(type(loaded), len(loaded))    # class <list> 2 (or 3 if you did the TRY)
print(loaded[0]["exercise"])
print(loaded == log)        # True - same data came back

# `with` closes the file for you when the block ends (in C you'd fclose()).

# TRY: open you REAL workouts.json in read mode only ("r"), json.load it,
#   and print type(), len(), and [0]["exercise"]. Don't write to it. 

with open("workouts.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(type(loaded), len(loaded))
print(type(loaded[0]))  # dict
print(loaded[0]["exercise"])

section("9. Deep nesting: read it one step at a time")
# An API-stype reply. Nested JSON is just sections 5 and 6 repeated.

reply_text = """
{
  "id": "msg_01",
  "stop_reason": "end_turn",
  "content": [
    {"type": "text", "text": "Next time: 3x13 at 10kg."},
    {"type": "text", "text": "Rest 2 min."}
  ],
  "usage": {"input_tokens":120, "output_tokens": 15}
}
"""

reply = json.loads(reply_text)

# The method: at each step ask "dict or list?"
#   dict -> ["key"]     list -> [number]

print(reply)
print(type(reply)) # dict

print(type(reply["content"])) # list

print(type(reply["content"][0])) # dict

print(reply["content"][0]["text"]) 
print(type(reply["content"][0]["text"])) # str

print(reply["usage"]["output_tokens"])

# Note: the real Anthropic SDK gives you OBJECT, not dicts, so you write 
# response.content[0].text (dot for objects)
# instead of reply["content"[0]["text"] (brackets for dicts)
# Same shape, same path - only the puncuation differs.

# Loop over every block and keep only text - what call_llm() does:

for block in reply["content"]:
    if block["type"] == "text":
        print("found text:", block["text"])

# TRY: write the path for input_tokens, then add a second content block
# {"type": "text", "text": "rest 2 min."} to reply_text and re-run

section("10. Bad JSON from outside: try/except")
# Text from a model or a user might not be valid JSON. json.loads raises JSONDEcodeError, and the probram crashes unless you catch it
# This is what parse_entry() already does.

for raw in ['{"exercise": "squat"}', "sure! Here is your workout:", ""]:
    try:
        parsed = json.loads(raw)
        print("ok:", parsed)
    except json.JSONDecodeError:
        print("not JSON:", repr(raw))

print("\nDone")
