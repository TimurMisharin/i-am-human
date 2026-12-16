"""Run python3 scripts/package.py to rebuild the two ChatGPT downloads."""

import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[1]
plugin = root / "plugins/i-am-human"
skill = plugin / "skills/draft-and-edit-prose/SKILL.md"
dist = root / "dist"
license_text = (root / "LICENSE").read_bytes()

# The ChatGPT copy uses the same skill without the local Codex reminder.
manifest = json.loads((plugin / "plugin.json").read_bytes())
del manifest["extensions"]["com.openai"]["hooks"]
body = skill.read_text(encoding="utf-8").split("---\n", 2)[2].strip()
link = r"\[([^\]]+)\]\(references/([a-z]{2})\.md\)"
codes = [code for _, code in re.findall(link, body)]
guides = [skill.parent / f"references/{code}.md" for code in codes]
if len(set(codes)) != len(codes) or set(guides) != set(skill.parent.glob("references/*.md")):
    raise ValueError("Match every guide to one link in SKILL.md")

dist.mkdir(exist_ok=True)
with ZipFile(dist / "i-am-human-chatgpt.zip", "w") as archive:
    # Keep the MIT notice in the archive without adding a runtime file.
    archive.comment = license_text
    files = {"plugin.json": (json.dumps(manifest, indent=2) + "\n").encode()}
    for path in [skill, *guides]:
        files[path.relative_to(plugin).as_posix()] = path.read_bytes()
    for name, content in files.items():
        entry = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, content, compress_type=ZIP_DEFLATED)

sections = [
    f"I am human · {manifest['version']} · ChatGPT project reference\n"
    "https://github.com/TimurMisharin/i-am-human",
    f"Use the editorial instructions and only the relevant sections of the {len(guides)} "
    "language guides below. This file installs no software, commands or hooks.",
    re.sub(link, r"\1 (guide \2 below)", body),
]
for guide in guides:
    sections.extend([f"=== Language guide {guide.stem} ===", guide.read_text(encoding="utf-8").strip()])
sections.extend(["=== License ===", license_text.decode().strip()])
(dist / "i-am-human-project.txt").write_bytes(("\n\n".join(sections) + "\n").encode())
