"""Write the five most recently pushed public repos into README.md."""
import json
import os
import re
import subprocess
from datetime import datetime

MONTHS = ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sep.", "Okt.", "Nov.", "Dez."]

owner = os.environ["OWNER"]
raw = subprocess.check_output(
    ["gh", "api", f"users/{owner}/repos?sort=pushed&per_page=30"], text=True
)
repos = [r for r in json.loads(raw) if not r["fork"] and r["name"].lower() != owner.lower()]

lines = []
for r in repos[:5]:
    d = datetime.strptime(r["pushed_at"][:10], "%Y-%m-%d")
    date = f"{d.day}. {MONTHS[d.month - 1]} {d.year}"
    lines.append(f"- [{r['name']}]({r['html_url']}) <sub>{date}</sub>")

with open("README.md", encoding="utf-8") as f:
    readme = f.read()

block = "<!-- recent:start -->\n" + "\n".join(lines) + "\n<!-- recent:end -->"
readme = re.sub(r"<!-- recent:start -->.*?<!-- recent:end -->", lambda _: block, readme, flags=re.S)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme)
