"""
json_basics.py - lists, then JSON (list + dict nested together)

Goad: read these without hesitating
log[0]["exercise"]
response.content[0].text
data["sessions"][1]["sets"][0]["reps"]

Run: python json_basics.py
Each section prints a header so you can match output to code.
# ERROR DEMO lines are commented out: uncomment one at a time to see the error.
# Try: lines are small changes for you to make.
"""

import json


def section(title):
    """print a visible header so the terminal output is easy to read"""
    print()
    print("=" * 10)
    print(title)
    print("=" * 10)


section("1. What a list is: an ordered row of values")
# A list stores values IN ORDER. You look things up by POSITION (index), not by key. 
# If you know C: like an array, but it can grow and shrink, 
# and it can hold mixed types. 
#
# Syntax: [value, value, ...]

reps = [12, 12, 10]
print(reps)
print(type(reps))       # <class 'list'>

for a in reps:
    print(a)


list = [1, 2, 3, 4, 5, 6, 7, 8]

for element in list:
    print(element)