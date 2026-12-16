"""Rebuild client manifests and ChatGPT downloads from the portable plugin."""

import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[1]
plugin = root / "plugins/i-am-human"
skill = plugin / "skills/draft-and-edit-prose/SKILL.md"
dist = root / "dist"
license_text = (root / "LICENSE").read_bytes()

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


manifest = json.loads((plugin / "plugin.json").read_bytes())
openai = manifest["extensions"]["com.openai"]
if openai["hooks"] != "./hooks.json" or not (plugin / "hooks.json").is_file():
    raise ValueError("The Codex Marketplace needs a path to the bundled hooks.json file")
metadata = {k: v for k, v in manifest.items() if k not in ("$schema", "extensions")}
catalog = json.loads((root / ".agents/plugins/marketplace.json").read_bytes())
marketplace = {
    "name": catalog["name"],
    "owner": manifest["author"],
    "description": manifest["description"],
    "plugins": [{
        "name": manifest["name"],
        "source": catalog["plugins"][0]["source"]["path"],
        "description": manifest["description"],
    }],
}
for client in (".claude-plugin", ".cursor-plugin"):
    write_json(root / client / "marketplace.json", marketplace)
    write_json(plugin / client / "plugin.json", metadata)

# Older Codex catalogs read top-level fields instead of the portable extension.
write_json(plugin / ".codex-plugin/plugin.json", {
    **metadata, "skills": "./skills/", **openai
})
(plugin / "LICENSE").write_bytes(license_text)
(plugin / "SECURITY.md").write_bytes((root / "SECURITY.md").read_bytes())

# The ChatGPT copy uses the same skill without the local Codex reminder.
del openai["hooks"]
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
    for path in [skill, *guides, plugin / openai["interface"]["composerIcon"]]:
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
