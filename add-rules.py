import re, shutil, sys
from pathlib import Path
begin = "<!-- resource-gate rules: begin -->"
end = "<!-- resource-gate rules: end -->"
block = sys.stdin.read().strip()
if not (block.startswith(begin) and block.endswith(end)
        and block.count(begin) == block.count(end) == 1):
    sys.exit(f"add-rules.py: stdin must contain exactly one rule block, from '{begin}' to '{end}' (e.g. < rule-block.md); nothing changed")
block += "\n"
for name in (".claude/CLAUDE.md", ".codex/AGENTS.md"):
    path = Path.home() / name
    if not path.parent.is_dir():
        continue
    text = path.read_text() if path.exists() else ""
    if path.exists() and not path.with_name(path.name + ".before-resource-gate").exists():
        shutil.copy2(path, path.with_name(path.name + ".before-resource-gate"))
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end) + r"\n?", re.S)
    new = pattern.sub(lambda _m: block, text) if pattern.search(text) else (text.rstrip() + "\n\n" + block if text.strip() else block)
    if new != text:
        path.write_text(new)
    print(path, "updated" if new != text else "unchanged")
