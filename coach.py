import json
from dotenv import load_dotenv
import anthropic
from parse import EXERCISES, MODEL
from main import load_log, last_entry, suggest_next

load_dotenv()
client = anthropic.Anthropic()

SYSTEM = """You are a home-workout coach.
Never invent weights or reps. Get them from your tools:
- plan_next for what to do next time
- get_history for what the user did before
All weights are in kg.
Keep answers short."""

TOOLS = [
    {
        "name": "plan_next",
        "description": "Get the user's last logged set for one exercise and the next set from their progression rule. Use whenever the user asks what to do next.",
        "input_schema": {
            "type": "object",
            "properties": {"exercise": {"type": "string", "enum": EXERCISES}},
            "required": ["exercise"],
        },
    },
    # ----- NEW -----
    {
        "name": "get_history",
        "description": "Get the user's past logged sets for one exercise, newest last. Use when the user asks what they did before or how an exercise has been going.",
        "input_schema": {
            "type": "object",
            "properties": {
                "exercise": {"type": "string", "enum": EXERCISES},
                "limit": {"type": "integer", "description": "How many recent entries to return. Default 5."},
            },
            "required": ["exercise"],          # limit is optional
        },
    },
]


def plan_next(exercise):
    entry = last_entry(load_log(), exercise)
    if entry is None:
        return {"error": f"no history for {exercise}"}
    return {"last": entry, "next": suggest_next(entry)}


# ----- NEW -----
def get_history(exercise, limit=5):
    matches = []
    for entry in load_log():
        if entry["exercise"] == exercise:
            matches.append(entry)
    if not matches:                            # empty list -> no history
        return {"error": f"no history for {exercise}"}
    return {"entries": matches[-limit:]}       # the last `limit` entries


def chat(user_text):
    messages = [{"role": "user", "content": user_text}]

    for _ in range(5):                      # safety fence: at most 5 rounds
        response = client.messages.create(
            model=MODEL,
            max_tokens=500,
            system=SYSTEM,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":   # model answered -> done
            break

        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue                          # skip thinking/text blocks
            print(f"[tool] {block.name}({block.input})")

            # ----- NEW: pick the function by name -----
            if block.name == "plan_next":
                output = plan_next(block.input["exercise"])
            elif block.name == "get_history":
                limit = block.input.get("limit", 5)   # optional: 5 if missing
                output = get_history(block.input["exercise"], limit)
            else:
                output = {"error": f"unknown tool {block.name}"}

            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(output),
            })
        messages.append({"role": "user", "content": results})

    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


if __name__ == "__main__":
    while True:
        text = input("you: ").strip()
        if text == "":
            break
        print("coach:", chat(text))