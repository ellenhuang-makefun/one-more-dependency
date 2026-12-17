import os
parts = []
parts.append("Just one: it takes the 3 a.m. pager, ")
parts.append("attends standup, and in the postmortem, ")
parts.append("it was the one who deployed.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w").write(entry)
print(entry)
