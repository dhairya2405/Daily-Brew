
import json
from pathlib import Path
from evaluate import summary

table = [
    "| Version | Avg input | Avg output | INR / 1000 | Avg latency (s) | Good / 15 |",
    "|---|---:|---:|---:|---:|---:|"
]

for name in ["baseline", "optimized"]:

    path = Path(f"results_{name}.json")

    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Run evaluate.py first.")

    rows = json.loads(path.read_text(encoding="utf-8"))

    if len(rows) != 15:
        raise ValueError(
            f"{name} has only {len(rows)} results. "
            "Complete all 15 questions first."
        )

    s = summary(rows)

    cost = (
        f"{s['cost_inr']:.4f}"
        if s['cost_inr'] is not None
        else "Not configured"
    )

    good = (
        f"{s['good_answers']}/15"
        if s['good_answers'] is not None
        else "Not graded"
    )

    table.append(
        f"| {name.capitalize()} "
        f"| {s['input_tokens']} "
        f"| {s['output_tokens']} "
        f"| {cost} "
        f"| {s['latency_s']} "
        f"| {good} |"
    )

readme = Path("README.md")
content = readme.read_text(encoding="utf-8")
lines = content.splitlines()

# Find existing performance table
start = None

for i, line in enumerate(lines):
    if "| Version |" in line and "Avg input" in line:
        start = i
        break

if start is not None:

    # Find the end of the existing Markdown table
    end = start

    while end < len(lines) and lines[end].strip().startswith("|"):
        end += 1

    lines[start:end] = table

    print("Existing performance table updated.")

else:

    # Add the table if it does not exist
    lines.extend([
        "",
        "## AI Performance Results",
        "",
        *table
    ])

    print("Performance table added to README.")

readme.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("\nUpdated performance table:\n")
print("\n".join(table))
print("\nREADME.md updated successfully!")