# object_basics.py - just enough objects to read `response`
# Run: python object_basics.py

# ==========
# 1. You already use objects. Every value is one.
# ==========
word = "  hello  "
print(type(word))       # <class 'str'> -> class is str
print(word.strip())     # .strip() is a METHOD (has ())

log = []
print(type(log))        # <class 'list'>
log.append("squat")     # .append() is a METHOD
print(log)

# ==========
# 2. A tiny homemade class, shaped like Anthropic's.
#   Read  it like a C struct. Ignore `self` for now:
#   It just means "the object being built".
# ==========
class Block:
    def __init__(self, type, text):
        self.type = type    # a field
        self.text = text    # a field

class Message:
    def __init__(self, stop_reason, content):
        self.stop_reason = stop_reason
        self.content = content  # a LIST of Block objects

# ==========
# 3. Make one object. The variable name is your choice.
# ==========
test_block = Block("text", "Hello world")
print(type(test_block))
print(test_block)
print(test_block.type)
print(test_block.text)

# ==========

r = Message(
    stop_reason="end_turn",
    content=[Block("text", "Next time: 3x13 at 10kg.")],
)

print(type(r))       # <class '__main__.Message'>
print(r.stop_reason) # dot -> a field
print(r.content)     # a list...
print(r.content[0])  # ... first item is a Block object
print(r.content[0].text) # brackets for the list, dot for the object

# ==========
# 4. Same loop as tool_peek.py / call_llm()
# ==========

r.content.append(Block("text", "Next time: Rest 2 min."))

for block in r.content:
    if block.type == "text":
        print("found text:", block.text)


# ==========
# 5. Same data as a dict, for comparison
# ==========
response_dict = {
    "stop_reason": "end_turn",
    "content": [{"type": "text", "text": "Next time: 3x13 at 10kg"},
                {"type": "text", "text": "Rest 2 min."}
    ],
}

print(response_dict["content"][0]["text"]) # brackets all the way

# ==========
# TRY (pick one, then go back to tool_peek.py):
# - Rename `response` to `r` everywhere. Does anything break? - It does not break since it is just a name of variable.
# - Add a second Block("text", "Rest 2 min.") to content and re-run.
# =========

print(response_dict["content"][1]["type"]) # "text"
print(response_dict["content"][1]["text"]) # "Rest 2 min."