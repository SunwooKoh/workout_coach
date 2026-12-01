from dotenv import load_dotenv
import anthropic
from parse import EXERCISES, MODEL
import json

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

print(type(TOOLS))
print(TOOLS)

print("-----")

TOOLS_json = json.dumps(TOOLS, indent=2)
print(type(TOOLS_json))
print(TOOLS_json)

response = client.messages.create(
    model=MODEL,
    max_tokens=300,
    tools=TOOLS,
    messages=[{"role": "user", "content": "what should I do for RDL next time?"}],
)

print(type(response))
print(response)