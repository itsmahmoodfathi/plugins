#!/usr/bin/env python3
"""Cut a release: bump a plugin's version (users only receive updates when it changes) and add a
CHANGELOG heading. Then commit, tag <plugin>--v<version> and push.
Usage: python3 tools/release.py creator-studio patch|minor|major "One line on what changed"
"""
import json
import sys
from datetime import date
from pathlib import Path


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    name, part, note = sys.argv[1], sys.argv[2], sys.argv[3]
    mf = Path("plugins") / name / ".claude-plugin" / "plugin.json"
    data = json.loads(mf.read_text())
    major, minor, patch = (int(x) for x in data["version"].split("."))
    if part == "major":
        major, minor, patch = major + 1, 0, 0
    elif part == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1
    data["version"] = f"{major}.{minor}.{patch}"
    mf.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    cl = Path("CHANGELOG.md")
    old = cl.read_text() if cl.exists() else "# Changelog\n"
    head, _, rest = old.partition("\n")
    cl.write_text(f"{head}\n\n## {name} {data['version']} ({date.today()})\n- {note}\n{rest}")
    print(f"{name} {data['version']}. Next: git commit -am 'Release {name} {data['version']}' && "
          f"git tag {name}--v{data['version']} && git push --follow-tags")


if __name__ == "__main__":
    main()
