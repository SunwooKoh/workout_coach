# ========================================================
# python dictionaries - biginner guide
#
# How to use this file:
#   - Run it: python dict_basics.py
#   - Each SECTION prints a header so you can match output to code.
#   - Lines marked "# ERROR DEMO" are commented out on purpose.
#       Uncomment one at a time to see the error, then comment out on purpose.
#   - "TRY:" lines are small changes for you to make yourself.
# ========================================================


def section(title):
    """Print a visible header so the terminal output is easy to read."""
    print()
    print("=" * 50)
    print(title)
    print("=" * 50)


# --------------------------------------------------------
section("1. What a dict is, and how to create one")
# --------------------------------------------------------
# A dict stores KEY -> VALUE pairs.
# If you know C: it's a hash table built into the language.
# You look things up by key (usually a string), not by position.
#
# Syntax: { key: value, key: value, ... }

model = {
    "name": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "temperature": 0.7,
}

print(model)
print(type(model))  # <class 'dict'>

empty = {}
print(empty)
print(type(empty))

# Rules:
#   - Keys are unique. Writing the same key twice keeps the LAST value.
#   - Keys must be unchangable (hashable): str, int, float, bool, None, tuples.
#   Lists and dicts can NOT be keys.
#   - Values can be anything: numbers, strings, lists, even other dickts.

dup = {"a":1, "a": 2}
print(dup)      #{'a': 2}

# TRY: make a dict describing yourself (name, birth year, city).

me = {"favorite color": "green", "current wish": "wanna be happy"}

print(me)

# --------------------------------------------------------
section("2. Reading values")
# --------------------------------------------------------
# Use SQUARE BRACKETS with the key.
#   ()  = call / do something (functions)
#   []  = look something up (lists by index, dicts by key)

print(model["name"])        # claude-sonnet-5-5
print(model["max_tokens"])      # 1024

# What if the key doesn't exist?
# print(model["top_]"])         # ERROR DEMO -> KeyError: 'top-p'

# .get() is the safe version. no crash if the key is missing.

print(model.get("top_p"))
print(model.get("top-p", 1.0))

# When to use which:
#   d[key]          -> the key MUST exist; a crash means a real bug
#   d.get(key, dflt)            -> the key is optional (common in API responses)

# --------------------------------------------------------
section("3. Adding and updating")
# --------------------------------------------------------
# Same syntax for both: d[key] = value
#   key doesn't exist -> it's ADDED
#   key exists      -> its value is REPLACED
# There's no .append() - that's for lists, which grow at the end.
# A dict has no "end"; you place things by key.

model["temperature"] = 0.2      #update(key existed)
model["stream"] = False     #add(new key)
print(model)

# Set several keys at once:
model.update({"top_p":0.9, "max_tokens": 2048})
print(model)

# TRY: add a key "system" with any string value, then print model

model["system"] = "You are a home workout coach."
print(model)

# --------------------------------------------------------
section("4. Removing: del vs pop")
# --------------------------------------------------------
# Way 1: del
del model["top_p"]
print(model)

# Way 2: .pop() - removes AND gives the value back
removed = model.pop("stream")
print("removed value:", removed)
print(model)

# pop with a default: no crash if the key is missing
print(model.pop("not_hear", "nothing to remove"))

# del model["not_here"]     # ERROR DEMO -> KeyError

# ---- why does del look different from a normal function?
#
# Compare: del model["top_p"] vs model.pop("top_p")
#
# del is a STATEMENT, like = if, return. It is not a function.
#
# The reason: a function only ever receives VALUES.
# When you call f(x), Python looks up x, gets the object, and passes the object in.
# The function never sees the name "x", or which slot
# in which dict the object came from. 
# So a function can't erase "the name x" or
# "the slot model['top_p]". It only knows the object.
#
# del works on a PLACE, the same way = does:
#   x = 5       put a value into the place "x"
#   del x       remove the place "x"
#   model["k"] = 5      put a value into the place
#   model["k"]
#   del model["k"]      remove the place model["k"]
#
# So del and = are a matched pair. Both act one the left-hand
# "where", not on a value. That's why both are syntax, not functions.
#
# This also explains the erorr you hit earlier:
#   del(model, "temperature")
# Python read this as "delete model, and delete 'temperature'".
# "temperature" is just a value, not a place, so: 
#       SyntaxError: cannot delete literal

#.pop() is different: it's a METHOD that belongs to the dict.
# The dict runs on itself, so it knows its own slots and can remove one.
# Because it's a function, it can also RETURN something
# (the removed value). del can't return anything.
#
# Rule of thumb:
#   del d[key]      -> just remove it
#   d.pop(key)      -> read it and use the value


# --------------------------------------------------------
section("5. Checking whether a key exists")
# --------------------------------------------------------
print("name" in model)      # True
print("top_p" in model)     # False
print("top_p" not in model)

# Note: `in` checks KEYS, not values.
print("claude-sonnet-5-5" in model)     #False - that's a value

if "temperature" in model:
    print("temperature is set to", model["temperature"])



# --------------------------------------------------------
section("6. Looping")
# --------------------------------------------------------
# Looping over a dict directly gives you its KEYS:
for key in model:
    print(key)

print("---")

# .items() gives (key, value) pairs. This is the one you'll use the most.

print(type(model.items()))
a = {"a": "aa"}
print(type(a))

for key, value in model.items():
    print(f"{key} = {value}")
    print(f"{type(key)}, {type(value)}")

print("---")

# Just keys or just values:
print(list(model.keys()))
print(list(model.values()))

# Order: dicts keep the order you inserted things (python 3.7+).

print("how many keys:", len(model))



# --------------------------------------------------------
section("7. Pattern: counting things")
# --------------------------------------------------------
# A very common use: count how often each item appears.
words = "the cat sat on the mat the end".split()
print(words)

counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
    # .get(w,0): "current count, or 0 if this is the first time"
print(counts)

# TRY: count the letters in your name instead of words.

name = "Koh Sunwoo"
counts = {}
for w in name:
    counts[w] = counts.get(w, 0) + 1
print(counts)

# --------------------------------------------------------
section("8. Nesting: dicts inside lists inside dicts")
# --------------------------------------------------------
# This is what LLM API data looks like.
# A chat history is a LIST of DICTS:
messages = [
    {"role": "user", "content": "plan a leg day"},
    {"role": "assistant", "content": "Squat, lunges, calf raises."},
]

print(messages)     #List
print(type(messages))

print(messages[0])      #Dictionary
print(type(messages[0]))

print(messages[0]["role"]) #String
print(type(messages[0]["role"]))      

messages.append({"role": "user", "content": "Make it 20 minutes."})     # list -> append

for msg in messages:
    print(f"[{msg['role']}] {msg['content']}")

# An API response is a DICT containing lists and other dicts:

response = {
    "id": "msg_01",
    "content": [{"type": "text", "text": "here's your plan."}],
    "usage": {"input_tokens": 52, "output_tokens": 18}
}

print(response["usage"]["input_tokens"])        #52
print(response["content"][0]["text"])       # "Here's your plan."
#       dict -> list -> dict -> value 

total = response["usage"]["input_tokens"] + response["usage"]["output_tokens"]
print("total tokens:", total)

# TRY: print the "type" of the first content block.

print(type(response["content"][0]))

# --------------------------------------------------------
section("9. Common mistakes (all commendted out)")
# --------------------------------------------------------
# print(model("name"))       # TypeError: 'dict' object is not callable
#                           # -> use [] not ()
# model.append("x")         # AttributeError: no 'append'
#                           # -> use model["key"]= value
# model.del("name")         # SyntaxError: del is a statement, not a method
#                           # -> use del model["name"] or model.pop("name")
# bad = {["a", "b"]: 1}     # TypeError: unhashable type: 'list'
#                           # -> use a tuple: {("a", "b"): 1}

# A sneaky one: assignment does NOT copy a dict.

a = {"x": 1}
b = a       # b is the SAME dict, not a copy (like two pointers in C)
b["x"] = 99
print(a)
print(type(a))

c = a.copy()    # a real (shallow) copy
c["x"] = 0
print(a, c)     # {'x': 99} {'x': 0}

print("\nDone.")