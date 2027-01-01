#!/usr/bin/env python3
"""Read-only marketplace metadata check. Never imports or runs a plugin."""
import json
import re
from pathlib import Path

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:[-+][A-Za-z0-9.-]+)?\Z")


def regular_file(root, parts):
    """Reject symlinks before following any candidate path."""
    current = root
    for part in parts:
        current = current / part
        if current.is_symlink():
            return None
    return current if current.is_file() else None


def load_object(root, parts, errors):
    relative = "/".join(parts)
    path = regular_file(root, parts)
    if path is None:
        errors.append(f"{relative}: missing regular file or symlink")
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        errors.append(f"{relative}: cannot read valid UTF-8 JSON")
        return None
    if not isinstance(data, dict):
        errors.append(f"{relative}: expected JSON object")
        return None
    return data


def check_marketplace(root):
    root = Path(root)
    errors = []
    catalog = load_object(root, [".claude-plugin", "marketplace.json"], errors)
    if catalog is None:
        return 0, errors
    if not isinstance(catalog.get("name"), str) or not SLUG.fullmatch(catalog["name"]):
        errors.append("marketplace.json: invalid marketplace name")
    entries = catalog.get("plugins")
    if not isinstance(entries, list):
        return 0, errors + ["marketplace.json: expected plugins array"]
    if not entries:
        errors.append("marketplace.json: empty plugins array")
    seen = set()
    for i, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            errors.append(f"marketplace plugin #{i}: expected object")
            continue
        name = entry.get("name")
        if not isinstance(name, str) or not SLUG.fullmatch(name):
            errors.append(f"marketplace plugin #{i}: invalid name")
            continue
        if name in seen:
            errors.append(f"{name}: duplicate marketplace entry")
            continue
        seen.add(name)
        if entry.get("source") != f"./plugins/{name}":
            errors.append(f"{name}: source must be its matching local plugin directory")
            continue
        version = entry.get("version")
        if not isinstance(version, str) or not VERSION.fullmatch(version):
            errors.append(f"{name}: marketplace version must be an explicit semantic version")
        manifest = load_object(root, ["plugins", name, ".claude-plugin", "plugin.json"], errors)
        if manifest is not None:
            if manifest.get("name") != name:
                errors.append(f"{name}: manifest name differs from marketplace")
            if manifest.get("version") != version:
                errors.append(f"{name}: manifest version differs from marketplace")
        if regular_file(root, ["plugins", name, "README.md"]) is None:
            errors.append(f"{name}: missing regular README.md or symlink")
    plugins_dir = root / "plugins"
    if plugins_dir.is_symlink() or not plugins_dir.is_dir():
        errors.append("plugins/: missing regular directory or symlink")
    else:
        for directory in sorted(plugins_dir.iterdir(), key=lambda p: p.name):
            # Report unregistered directory names without inspecting their content.
            if directory.is_symlink():
                errors.append("plugins/: symlink entries are not supported")
            elif directory.is_dir() and directory.name not in seen:
                errors.append(f"plugins/{directory.name}: directory not listed in marketplace")
    return len(seen), errors


def main():
    root = Path(__file__).resolve().parents[1]
    count, errors = check_marketplace(root)
    if errors:
        print(f"Marketplace check failed ({count} distinct entries):")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Marketplace metadata check passed: {count} plugins, matching local manifests and READMEs.")
    print("No plugins, skills, hooks or installation commands were run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
