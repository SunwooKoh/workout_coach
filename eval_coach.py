import coach
# (questions, took we expect, or None = no tool)

CASES = [
    ("what should I do next for RDL", "plan_next"),
    ("next push-up session?", "plan_next"),
    ("how has push-up been going?", "get_history"),
    ("what did I do for RDL before?", "get_history"),
    ("what's the weather today?", None),
    ("hi coach", None),
]

passed = 0
for question, expected in CASES:
    coach.TOOL_CALLS.clear() # reset before each case
    answer = coach.chat(question)
    if expected is None:
        tool_ok = (coach.TOOL_CALLS == []) # no tool at all
    else:
        tool_ok = (expected in coach.TOOL_CALLS)
    unit_ok = "lb" not in answer.lower() # never pounds
    ok = tool_ok and unit_ok
    if ok:
        passed += 1
    print("PASS" if ok else "FAIL", "|", question, "|", coach.TOOL_CALLS, "|", answer)

print(f"\n{passed}/{len(CASES)} passed")