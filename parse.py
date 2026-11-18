import json
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"

EXERCISES = [
    "pull-up", "chin-up", "push-up", "dip", "overhead-press", "one-arm-row", "lateral-raise", "overhead-tricep-extension", "bicep-curl", "hammer-curl", "romanian-deadlift", "bulgarian-split-squat", "calf-raise", "hip-thrust", "ab-wheel", "side-lying-glute-raise", "squat", "glute-bridge",
]

SYSTEM_PROMPT = f"""you turn a workout note into JSON.

Return ONLY a JSON object with these keys:
- "exercise": one name from this list: {", ".join(EXERCISES)}
- "sets": integer
- "reps": integer
- "weight": number in kg, 0 for bodyweight

Map misspellings, abbreviations, and korean names to the closest exercise in the list.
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

def parse_entry(text):
    raw = call_llm(SYSTEM_PROMPT, text)
    print("raw:", raw)
    return json.loads(raw)

if __name__ == "__main__":
    while True:
        text = input("workout (blank to quit): ")
        if text == "":
            break
        print(parse_entry(text))
        

