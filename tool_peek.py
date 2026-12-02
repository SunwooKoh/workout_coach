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
response = client.messages.create(
    model=MODEL,
    max_tokens=300,
    tools=TOOLS,
    messages = [{"role": "user", "content": "what should I do for RDL next time?"}],
)

print(response.model_dump_json(indent=2)) # full view, seen in piece 1
print("stop_reason:", response.stop_reason)
for block in response.content:
    print(block)

print(" -----")

# ===== piece 2: do what the model asked =====
for block in response.content:
    if block.type == "tool_use":
        print("model asked for:", block.name, block.input)
        output = plan_next(block.input["exercise"])
        print("my function returned:", output)