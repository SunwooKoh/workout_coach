import json
import os
from datetime import date
from parse import parse_entry

STEP = 2.5
MAX_WEIGHT = 30
TOP_REPS = 15
RESET_REPS = 8

FILE = "workouts.json"


def load_log():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)


def save_log(log):
    with open(FILE, "w") as f:
        json.dump(log, f, indent=2)


def normalize(name):
    return name.strip().lower().replace("_", "-").replace(" ", "-")


def ask_entry():
    exercise = normalize(input("exercise: "))
    sets = int(input("sets: "))
    reps = int(input("reps: "))
    weight = float(input("weight (kg, 0 = bodyweight): "))
    return {
        "date": date.today().isoformat(),
        "exercise": exercise,
        "sets": sets,
        "reps": reps,
        "weight": weight,
    }


def show_history(log):
    name = input("exercise (blank = all): ").strip().lower()
    for e in log:
        if name == "" or e["exercise"] == name:
            print(
                f"{e['date']}  {e['exercise']}  {e['sets']}x{e['reps']} @ {e['weight']}kg"
            )


def last_entry(log, exercise):
    for e in reversed(log):
        if e["exercise"] == exercise:
            return e
    return None


def suggest_next(entry):
    sets = entry["sets"]
    reps = entry["reps"]
    weight = entry["weight"]

    if reps >= TOP_REPS and weight > 0 and weight + STEP <= MAX_WEIGHT:
        return {"sets": sets, "reps": RESET_REPS, "weight": weight + STEP}
    return {"sets": sets, "reps": reps + 1, "weight": weight}


if __name__ == "__main__":
    log = load_log()
    choice = input("log, manual, history, last or next? ").strip().lower()

    if choice == "log":
        text = input("what did you do? ").strip()
        entry, error = parse_entry(text)
        if error:
            print("not saved:", error)
        else:
            entry = {
                "date": date.today().isoformat(),
                "exercise": entry["exercise"],
                "sets": entry["sets"],
                "reps": entry["reps"],
                "weight": entry["weight"],
            }
            log.append(entry)
            save_log(log)
            print(f"saved. total entries: {len(log)}")
    elif choice == "history":
        show_history(log)
    elif choice == "last":
        name = normalize(input("exercise: "))
        e = last_entry(log, name)
        if e is None:
            print(f"no history for {name}")
        else:
            print(
                f"last {name}: {e['sets']}x{e['reps']} @ {e['weight']}kg on {e['date']}"
            )
    elif choice == "next":
        name = normalize(input("exercise: "))
        e = last_entry(log, name)
        if e is None:
            print(f"no history for {name}")
        else:
            s = suggest_next(e)
            print(f"last: {e['sets']}x{e['reps']} @ {e['weight']}kg")
            print(f"next: {s['sets']}x{s['reps']} @ {s['weight']}kg")
    elif choice == "manual":
        entry = ask_entry()
        log.append(entry)
        save_log(log)
        print(f"saved. total entries: {len(log)}")
    else:
        print("unknown command")
