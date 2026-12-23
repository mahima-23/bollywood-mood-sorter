import json, time
from prompts import PROMPTS, MODEL, ask

DELAY = 4
cases = json.load(open("test_cases.json"))
scores, misses = {}, {}

for name, prompt in PROMPTS.items():
    right, misses[name] = 0, []
    for c in cases:
        got = ask(prompt, c["input"])
        if got == c["answer"]:
            right += 1
        else:
            misses[name].append((c["input"], c["answer"], got))
        time.sleep(DELAY)
    scores[name] = right
    print(f"{name}: {right}/{len(cases)}")


with open("results.json", "w", encoding="utf-8") as f:
    json.dump({"scores": scores, "total": len(cases), "misses": misses}, f, indent=2)
    
with open("results.md", "w", encoding="utf-8") as f:
    f.write(f"# Results ({MODEL})\n\n| Prompt | Score |\n|---|---|\n")
    for n, s in scores.items():
        f.write(f"| {n} | {s}/{len(cases)} ({s/len(cases):.0%}) |\n")
    f.write("\n## Mistakes\n")
    for n, m in misses.items():
        f.write(f"\n### {n}\n")
        for text, ans, got in m:
            f.write(f"- {text} -> expected **{ans}**, got **{got}**\n")
print("Saved results.md")