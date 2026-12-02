# coach.py — milestone 4, step 2: tool use
#
# Big picture:
#   The model runs on Anthropic's servers. It can't see your files or run your code.
#   We hand it a MENU of tools (plain data). If it wants one, it sends back a
#   REQUEST ("please run plan_next with exercise=...").
#   OUR code runs the real function locally and sends the result back.
#   Then the model answers using real numbers instead of guessing.

import json                      # turn dicts into text for the tool_result
from dotenv import load_dotenv   # reads ANTHROPIC_API_KEY from .env
import anthropic                 # Anthropic's SDK (the API client)

# Reuse what you already built. Each thing is defined in exactly one place.
from parse import EXERCISES, MODEL                     # exercise list + model name
from main import load_log, last_entry, suggest_next    # log + rule functions
# Importing main runs main.py top to bottom once (FILE, STEP, ... get created
# in main's namespace). The menu does NOT run, thanks to the __name__ guard.
# These functions keep looking up FILE, STEP etc. in main.py, not here.

load_dotenv()                    # put the key from .env into the environment
client = anthropic.Anthropic()   # the client finds the key there automatically


# ---------------------------------------------------------------------------
# SYSTEM: the coach's job description, sent with every request.
# The key line pushes the model to CHECK (call the tool) instead of GUESS.
# ---------------------------------------------------------------------------
SYSTEM = """You are a home-workout coach.
Never invent weights or reps. Get them from the plan_next tool.
Keep answers short."""


# ---------------------------------------------------------------------------
# TOOLS: the menu the model sees. This is DATA, not a function.
# The model never gets your Python function, only this description of it.
#
# Fixed by Anthropic's API format: outer list, one dict per tool, and the keys
#   "name", "description", "input_schema" (exact spelling, or the API errors).
# Inside input_schema is JSON Schema (an open standard): "type", "properties",
#   "enum", "required".
# Your choices: the variable name TOOLS, "plan_next", "exercise", the wording.
# ---------------------------------------------------------------------------
TOOLS = [
    {
        # What the model calls it. Our loop below checks this string.
        "name": "plan_next",
        # WHEN to use it. The model reads this to decide, so write it like an instruction.
        "description": "Get the user's last logged set for one exercise and the next set from their progression rule. Use whenever the user asks what to do next.",
        # WHAT input it takes.
        "input_schema": {
            "type": "object",              # the input is a dict...
            "properties": {
                # ...with one field, "exercise": a string that must be EXACTLY
                # one of your names. So "RDL" gets sent as "romanian-deadlift",
                # which is what last_entry needs to match your log.
                "exercise": {"type": "string", "enum": EXERCISES},
            },
            "required": ["exercise"],      # can't be left out
        },
    }
]


# ---------------------------------------------------------------------------
# plan_next: the REAL function. Plain Python, runs on your machine.
# The model never sees this code. It only sees the TOOLS description above.
# ---------------------------------------------------------------------------
def plan_next(exercise):
    # Nested call, inside out. Same as:
    #   log = load_log()                   -> list of dicts from workouts.json
    #   entry = last_entry(log, exercise)  -> most recent matching dict, or None
    entry = last_entry(load_log(), exercise)
    if entry is None:
        # No history. Send the model an error. It can explain it in friendly words.
        return {"error": f"no history for {exercise}"}
    # Send both, so the model can say "last time 3x12, now try 3x13".
    return {"last": entry, "next": suggest_next(entry)}


# ---------------------------------------------------------------------------
# chat: the loop where the roles reverse.
#
# Example trace for "what should I do for RDL next time?":
#   Round 1: we send   [user question] + TOOLS
#            model:    stop_reason="tool_use", block: plan_next({"exercise": "romanian-deadlift"}), id=abc
#            we:       run plan_next locally, wrap the result as tool_result for id=abc
#   Round 2: we send   [user question, assistant's request, user: tool_result]
#            model:    stop_reason="end_turn", text: "Last time 3x12 @ 10kg. Try 3x13."
#            we:       break, return the text
#
# "how's the weather?" -> the model answers in round 1, no tool, loop ends right away.
# ---------------------------------------------------------------------------
def chat(user_text):
    # The conversation starts as one user message.
    # The model has NO memory between calls, so we resend this whole list every round.
    messages = [{"role": "user", "content": user_text}]

    for _ in range(5):   # at most 5 rounds: cost + runaway cap. "_" = unused loop variable
        # Same call as in parse.py, plus tools=. These are keyword arguments
        # (named inputs, order doesn't matter), all plain data.
        response = client.messages.create(
            model=MODEL,
            max_tokens=500,
            system=SYSTEM,
            tools=TOOLS,
            messages=messages,
        )

        # Save the model's reply into the history (even if it's a tool request).
        messages.append({"role": "assistant", "content": response.content})

        # Didn't ask for a tool? Then it's finished answering. Stop looping.
        if response.stop_reason != "tool_use":
            break

        # It asked for a tool. Find each request block and run it ourselves.
        results = []
        for block in response.content:
            # The dispatch: the model names a function by STRING, we check the string
            # and call the real function. A request for a tool we didn't build is ignored.
            if block.type == "tool_use" and block.name == "plan_next":
                print(f"[tool] plan_next({block.input})")       # debugging window
                output = plan_next(block.input["exercise"])     # block.input is a dict
                results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,          # matches the answer to its request
                    "content": json.dumps(output),    # results travel as text
                })

        # The tool results go back as a "user" message.
        # (From the model's side, everything that isn't the model is the user side.)
        messages.append({"role": "user", "content": results})

    # Return the first text block of the last reply (same idea as call_llm in parse.py).
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


# ---------------------------------------------------------------------------
# Runs only with `python coach.py`, not when another file imports coach.
# Press Enter on an empty line to quit.
# Run it from inside the workout_coach folder: "workouts.json" is a relative path,
# found relative to where your terminal is.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    while True:
        text = input("you: ").strip()
        if text == "":
            break
        print("coach:", chat(text))

print(json.dumps(TOOLS, indent=2))   # TOOLS is just data: it prints like any JSON file
print(type(TOOLS[0]["input_schema"]["properties"]["exercise"]["enum"]))  # <class 'list'>, your EXERCISES``