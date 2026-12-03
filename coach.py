import json
from dotenv import load_dotenv
import anthropic
from parse import EXERCISES, MODEL
from main import load_log, last_entry, suggest_next

load_dotenv()
client = anthropic.Anthropic()

SYSTEM = """You are a home-workout coach.
Never invent weights or reps. Get them from the plan_next tool.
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
    }
]


def plan_next(exercise):
    entry = last_entry(load_log(), exercise)
    if entry is None:
        return {"error": f"no history for {exercise}"}
    return {"last": entry, "next": suggest_next(entry)}


def chat(user_text):
    messages = [{"role": "user", "content": user_text}]

    for _ in range(5):                      # safety fence: at most 5 rounds
        response = client.messages.create(  # piece 1: ask
            model=MODEL,
            max_tokens=500,
            system=SYSTEM,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":   # model answered -> done
            break

        results = []                              # piece 2: run what it asked
        for block in response.content:
            if block.type == "tool_use" and block.name == "plan_next":
                print(f"[tool] plan_next({block.input})")
                output = plan_next(block.input["exercise"])
                results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(output),
                })
        messages.append({"role": "user", "content": results})   # piece 3: send back
        # ...and the loop goes around again

    for block in response.content:          # final answer: the text block
        if block.type == "text":
            return block.text
    return ""


if __name__ == "__main__":
    while True:
        text = input("you: ").strip()
        if text == "":
            break
        print("coach:", chat(text))