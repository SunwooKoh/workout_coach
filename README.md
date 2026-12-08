# Workout Coach

A small Telegram bot that logs home workouts from plain language and plans the next session.
You type `did 3x12 RDL at 10kg`; it saves a validated entry. You ask `what's next for RDL?`; it answers `3x13 @ 10 kg` from a progression rule in code.

Built with Python and Claude Haiku (Anthropic API, tool use).

## What it does

- **Log** a set from plain language, including abbreviations and Korean (`OHP 4x8 12.5kg`, `스쿼트 4x10 20kg`).
- **History**: "how has push-up been going?"
- **Plan** the next session from the last logged set.
- **Remembers the conversation**, so "what's next for *it*?" works. `/reset` clears it.

## Design choices

**1. The model steers, the code decides.**
Progression rules live in Python (`suggest_next` in `main.py`), not in the prompt: add 1 rep per session; at 15 reps add 2.5 kg and drop to 8 reps (capped at 30 kg). The model never makes up numbers. It calls a tool and repeats what the tool returns.

**2. Tool use with a fence around it.**
The model gets three tools (`coach.py`):

| Tool | Kind | What it does |
|---|---|---|
| `plan_next` | read | last set + next set from the rule |
| `get_history` | read | recent entries for one exercise |
| `log_set` | write | saves one set to `workouts.json` |

The code decides what the model can do: exercise names are an `enum` (the model can't invent `bench-press`), the tool loop stops after 5 rounds, and the system prompt says "never invent weights or reps" and "all weights are in kg".

**3. Never trust model output.**
Every entry passes `validate_entry` (`parse.py`) before it is written: exercise must be in the list, sets/reps positive integers, weight a non-negative number. The parse prompt also has a way out (`{"error": "unknown exercise"}`), so the model doesn't need to force a match. Invalid JSON is caught, too.
Example from testing: "did push-ups" (no numbers) → the model returned nulls → `validate_entry` rejected it, and nothing was saved.

**4. Evals with a pass rate.**
- `eval_parse.py`: **30/30**: English, Korean, abbreviations, decimals, word order, and inputs that must be rejected (pizza, "ran 5km", deadlift, bench).
- `eval_coach.py`: **6/6**: right tool for the question, no tool for off-topic questions, never answers in lb.

The evals found real bugs: "bench 3x10 60kg" was mapped to the "closest" exercise (push-up @ 60 kg), and an answer once said "10 lb". Both are fixed and stay covered by the evals.

**5. Small, single-user deploy.**
`bot.py` uses python-telegram-bot with polling (no public server or webhook needed). It only answers my own chat id, so strangers can't spend API credit or write to the log.

## Known limits

- Conversation memory lives in RAM: restarting the bot forgets it (the workout log is safe in `workouts.json`).
- One user, one JSON file. No database.
- kg only. Bodyweight exercises just get +1 rep each session (to revisit after real use).

## Real use

Used for my own workouts from 2026-12-08. _(What broke and what I changed: to be added.)_

## Run it

```
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows; on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```
Copy `.env.example` to `.env` and fill in your Anthropic API key, a Telegram bot token from @BotFather, and your chat id.

```
python bot.py          # Telegram bot
python coach.py        # same coach in the terminal
python eval_parse.py   # parse evals
python eval_coach.py   # coach evals
```

## Files

| File | Role |
|---|---|
| `bot.py` | Telegram front end |
| `coach.py` | chat loop, tools, tool dispatch |
| `parse.py` | plain-language → JSON, `validate_entry` |
| `main.py` | log storage, progression rule, simple menu without the bot |
| `eval_parse.py`, `eval_coach.py` | eval suites |