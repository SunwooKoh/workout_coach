import json
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"

EXERCISES = [
    "pull-up",
    "chin-up",
    "push-up",
    "dip",
    "overhead-press",
    "one-arm-row",
    "lateral-raise",
    "overhead-tricep-extension",
    "bicep-curl",
    "hammer-curl",
    "romanian-deadlift",
    "bulgarian-split-squat",
    "calf-raise",
    "hip-thrust",
    "ab-wheel",
    "side-lying-glute-raise",
    "squat",
    "glute-bridge",
]

SYSTEM_PROMPT = f"""you turn a workout note into JSON.

Return ONLY a JSON object with these keys:
- "exercise": one name from this list: {", ".join(EXERCISES)}
- "sets": integer
- "reps": integer
- "weight": number in kg, 0 for bodyweight

Map misspellings, abbreviations, and korean names to the matching exercise in the list.
If the exercise is not in the list, return {{"error": "unknown exercise"}} instead.
No explanation, no markdown, just the JSON object."""


def call_llm(system, user_text):
    response = client.messages.create(
        model=MODEL,
        max_tokens=200,
        system=system,
        messages=[{"role": "user", "content": user_text}],
    )
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


def validate_entry(data):
    if not isinstance(data, dict):
        return None, "not a JSON object"
    if "error" in data:
        return None, data["error"]
    if data.get("exercise") not in EXERCISES:
        return None, f"unknown exercise: {data.get('exercise')}"
    for key in ("sets", "reps"):
        value = data.get(key)
        if not isinstance(value, int) or value <= 0:
            return None, f"bad {key}: {value}"

    weight = data.get("weight")
    if not isinstance(weight, (int, float)) or weight < 0:
        return None, f"bad weight: {weight}"
    return data, None


def parse_entry(text):
    raw = call_llm(SYSTEM_PROMPT, text)
    print("raw:", raw)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None, "model did not return JSON"
    return validate_entry(data)


if __name__ == "__main__":
    while True:
        text = input("workout (blank to quit): ").strip()
        if text == "":
            break
        entry, error = parse_entry(text)
        if error:
            print("rejected:", error)
        else:
            print("ok:", entry)
