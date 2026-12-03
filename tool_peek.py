import json
from dotenv import load_dotenv
import anthropic
from parse import EXERCISES, MODEL
from main import load_log, last_entry, suggest_next

load_dotenv()
client = anthropic.Anthropic()

TOOLS = [
    {
        "name": "plan_next",
        "description": "Get the next set for one exercise. Use when the user asks what to do next.",
        "input_schema": {
            "type": "object",
            "properties": {"exercise": {"type": "string", "enum": EXERCISES}},
            "required": ["exercise"],
        },
    }
]


# ===== Your own function. The model never runs this; your code does. =====
def plan_next(exercise):
    entry = last_entry(load_log(), exercise)
    if entry is None:
        return {"error": f"no history for {exercise}"}
    return {"last": entry, "next": suggest_next(entry)}


# ===== Piece 1: ask the model (it replies with a tool_use request) =====
messages = [{"role": "user", "content": "what should I do for RDL next time?"}]

response = client.messages.create(
    model=MODEL,
    max_tokens=300,
    tools=TOOLS,
    messages=messages,
)
print("round 1 stop_reason:", response.stop_reason)

# ===== Piece 2: do what the model asked =====
results = []
for block in response.content:
    if block.type == "tool_use":
        print("model asked for:", block.name, block.input)
        output = plan_next(block.input["exercise"])
        print("my function returned:", output)
        results.append({
            "type": "tool_result",
            "tool_use_id": block.id,          # the ticket number from the request
            "content": json.dumps(output),    # your answer, as JSON text
        })

# ===== Piece 3: send it all back =====
messages.append({"role": "assistant", "content": response.content})  # model's reply, untouched
messages.append({"role": "user", "content": results})                # your tool_result

print("-----")
print("messages now has", len(messages), "items:")
for m in messages:
    print(" ", m["role"])

response2 = client.messages.create(
    model=MODEL,
    max_tokens=300,
    tools=TOOLS,
    messages=messages,
)
print("-----")
print("round 2 stop_reason:", response2.stop_reason)
for block in response2.content:
    if block.type == "text":
        print("coach:", block.text)