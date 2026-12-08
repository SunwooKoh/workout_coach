from parse import parse_entry

# (input text, expected entry or None if it should be rejected)
CASES = [
    ("벤치 3x10 60kg", None),  # bench isn't in EXERCISES -> reject
    ("push-ups 3x15", {"exercise": "push-up", "sets": 3, "reps": 15, "weight": 0}),
    (
        "RDL 3x12 10kg",
        {"exercise": "romanian-deadlift", "sets": 3, "reps": 12, "weight": 10},
    ),
    (
        "squat 3x20 bodyweight",
        {"exercise": "squat", "sets": 3, "reps": 20, "weight": 0},
    ),
    ("pizza", None),
    ("I am lonely", None),
    # Korean names
    ("푸쉬업 3x12", {"exercise": "push-up", "sets": 3, "reps": 12, "weight": 0}),
    ("스쿼트 4x10 20kg", {"exercise": "squat", "sets": 4, "reps": 10, "weight": 20}),
    ("딥스 3x8", {"exercise": "dip", "sets": 3, "reps": 8, "weight": 0}),
    # abbreviations / misspellings / phrasing
    (
        "OHP 4x8 12.5kg",
        {"exercise": "overhead-press", "sets": 4, "reps": 8, "weight": 12.5},
    ),
    (
        "lat raise 3x15 5kg",
        {"exercise": "lateral-raise", "sets": 3, "reps": 15, "weight": 5},
    ),
    (
        "pushup 3 sets of 12",
        {"exercise": "push-up", "sets": 3, "reps": 12, "weight": 0},
    ),
    (
        "hammer curls 3x12 8kg",
        {"exercise": "hammer-curl", "sets": 3, "reps": 12, "weight": 8},
    ),
    (
        "bulgarian split squat 3x10 10kg",
        {"exercise": "bulgarian-split-squat", "sets": 3, "reps": 10, "weight": 10},
    ),
    (
        "calf raises 4x20",
        {"exercise": "calf-raise", "sets": 4, "reps": 20, "weight": 0},
    ),
    (
        "hip thrust 3x10 20kg",
        {"exercise": "hip-thrust", "sets": 3, "reps": 10, "weight": 20},
    ),
    ("ab wheel 3x10", {"exercise": "ab-wheel", "sets": 3, "reps": 10, "weight": 0}),
    # should be rejected
    ("deadlift 3x5 100kg", None),  # not in list; tempting to map to RDL
    ("ran 5km", None),
    ("3x10", None),  # no exercise named
    (
        "RDL 10kg 3x12",
        {"exercise": "romanian-deadlift", "sets": 3, "reps": 12, "weight": 10},
    ),
    (
        "3 sets 10 reps bicep curl 7.5kg",
        {"exercise": "bicep-curl", "sets": 3, "reps": 10, "weight": 7.5},
    ),
    ("pull ups 4x6", {"exercise": "pull-up", "sets": 4, "reps": 6, "weight": 0}),
    ("친업 3x6", {"exercise": "chin-up", "sets": 3, "reps": 6, "weight": 0}),
    (
        "글루트 브릿지 3x15",
        {"exercise": "glute-bridge", "sets": 3, "reps": 15, "weight": 0},
    ),
    (
        "tricep ext 3x12 6kg",
        {"exercise": "overhead-tricep-extension", "sets": 3, "reps": 12, "weight": 6},
    ),
    (
        "one arm row 3x10 12kg",
        {"exercise": "one-arm-row", "sets": 3, "reps": 10, "weight": 12},
    ),
    (
        "side lying glute raise 3x15",
        {"exercise": "side-lying-glute-raise", "sets": 3, "reps": 15, "weight": 0},
    ),
    # should be rejected
    ("bench press 3x10 40kg", None),
    ("did push-ups", None),  # no numbers: must not invent sets/reps
]

passed = 0
for text, expected in CASES:
    entry, error = parse_entry(text)
    ok = entry == expected
    if ok:
        passed += 1
    print("PASS" if ok else "FAIL", "|", text, "|", entry or error)

print(f"\n{passed}/{len(CASES)} passed")
