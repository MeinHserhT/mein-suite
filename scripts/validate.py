#!/usr/bin/env python3
"""Zero-dependency validator for the mein-suite plugin repository."""

from __future__ import annotations

import glob
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED_TOP_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
ALLOWED_AGY_MANIFEST_KEYS = {"name", "author", "homepage", "repository", "disabled"}
SECRET_RE = re.compile(
    r"(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|"
    r"AIza[0-9A-Za-z_-]{35}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY)"
)
MAX_SKILL_BYTES = 20_000
MAX_SKILL_LINES = 500
MAX_RULE_BYTES = 24_000
MAX_DESC_CHARS = 1024
WARN_DESC_CHARS = 500


def parse_frontmatter(text: str, rel: str, errors: list[str]) -> tuple[dict[str, object], str]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        errors.append(f"{rel}: missing YAML frontmatter")
        return {}, text
    fm_text, body = m.group(1), m.group(2)
    data: dict[str, object] = {}
    meta: dict[str, str] = {}
    in_meta = False
    for lineno, raw_line in enumerate(fm_text.splitlines(), 2):
        if not raw_line.strip():
            continue
        if raw_line.startswith("  "):
            if not in_meta:
                errors.append(f"{rel}:{lineno}: unexpected indented frontmatter line")
                continue
            k, sep, v = raw_line.strip().partition(":")
            if not sep:
                errors.append(f"{rel}:{lineno}: malformed metadata entry")
                continue
            meta[k.strip()] = v.strip()
        else:
            in_meta = False
            k, sep, v = raw_line.partition(":")
            if not sep:
                errors.append(f"{rel}:{lineno}: malformed frontmatter entry")
                continue
            key = k.strip()
            val = v.strip()
            if key not in ALLOWED_TOP_KEYS:
                errors.append(f"{rel}:{lineno}: disallowed top-level frontmatter key '{key}'")
            if key == "metadata":
                in_meta = True
                data["metadata"] = meta
            elif key == "description":
                if val.startswith("|"):
                    errors.append(f"{rel}:{lineno}: description must not use literal '|' block")
                if val.startswith("'") and val.endswith("'") and len(val) >= 2:
                    inner = val[1:-1]
                    if "'" in inner:
                        errors.append(f"{rel}:{lineno}: unescaped single quote inside description")
                    data[key] = inner
                else:
                    data[key] = val.strip('"')
            else:
                data[key] = val
    return data, body


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Antigravity plugin.json
    agy_path = os.path.join(ROOT, "plugin.json")
    try:
        agy = json.load(open(agy_path, encoding="utf-8"))
        if agy.get("name") != "mein-suite":
            errors.append(f"plugin.json: expected name 'mein-suite', got {agy.get('name')!r}")
        extra = set(agy.keys()) - ALLOWED_AGY_MANIFEST_KEYS
        if extra:
            errors.append(f"plugin.json: unknown keys {sorted(extra)}")
    except Exception as exc:
        errors.append(f"plugin.json: invalid JSON ({exc})")

    # 2. Claude Code .claude-plugin/plugin.json
    cc_path = os.path.join(ROOT, ".claude-plugin", "plugin.json")
    try:
        cc = json.load(open(cc_path, encoding="utf-8"))
        if cc.get("name") != "mein-suite":
            errors.append(f".claude-plugin/plugin.json: unexpected name {cc.get('name')!r}")
        if cc.get("skills") != "./skills":
            errors.append(f".claude-plugin/plugin.json: skills must be './skills'")
    except Exception as exc:
        errors.append(f".claude-plugin/plugin.json: invalid JSON ({exc})")

    # 3. rules/AGENTS.md
    rules_path = os.path.join(ROOT, "rules", "AGENTS.md")
    if not os.path.isfile(rules_path):
        errors.append("rules/AGENTS.md: missing")
        rules_text = ""
    else:
        rules_raw = open(rules_path, "rb").read()
        rules_text = rules_raw.decode("utf-8")
        if len(rules_raw) >= MAX_RULE_BYTES:
            errors.append(f"rules/AGENTS.md: exceeds {MAX_RULE_BYTES} bytes ({len(rules_raw)})")

    # 4. Skills
    skill_dirs = sorted(glob.glob(os.path.join(ROOT, "skills", "*")))
    if not skill_dirs:
        errors.append("skills/: no skill directories found")

    names: set[str] = set()
    refs_by_skill: dict[str, set[str]] = {}
    descs: dict[str, set[str]] = {}
    stop = {
        "the", "and", "for", "or", "a", "an", "to", "of", "in", "on", "with",
        "use", "when", "by", "as", "is", "are", "from", "that", "it",
    }

    for sd in skill_dirs:
        if not os.path.isdir(sd):
            continue
        dirname = os.path.basename(sd)
        sk_path = os.path.join(sd, "SKILL.md")
        rel = os.path.relpath(sk_path, ROOT)
        if not os.path.isfile(sk_path):
            errors.append(f"{rel}: missing SKILL.md")
            continue

        raw = open(sk_path, "rb").read()
        text = raw.decode("utf-8")
        lines = text.splitlines()

        if len(raw) >= MAX_SKILL_BYTES:
            errors.append(f"{rel}: {len(raw)} bytes >= {MAX_SKILL_BYTES} byte cap")
        if len(lines) >= MAX_SKILL_LINES:
            errors.append(f"{rel}: {len(lines)} lines >= {MAX_SKILL_LINES} line cap")

        fm, body = parse_frontmatter(text, rel, errors)
        name_val = str(fm.get("name", ""))
        desc_val = str(fm.get("description", ""))

        if name_val != dirname:
            errors.append(f"{rel}: name '{name_val}' != directory '{dirname}'")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name_val) or len(name_val) > 64:
            errors.append(f"{rel}: invalid name '{name_val}'")
        if not desc_val or len(desc_val) > MAX_DESC_CHARS:
            errors.append(f"{rel}: invalid description length ({len(desc_val)})")
        elif len(desc_val) > WARN_DESC_CHARS:
            warnings.append(f"{rel}: description is {len(desc_val)} chars (> {WARN_DESC_CHARS})")
        if "Use when" not in desc_val:
            errors.append(f"{rel}: description missing 'Use when' trigger clause")
        if rules_text and f"`{name_val}`" not in rules_text:
            errors.append(f"rules/AGENTS.md: missing router entry for `{name_val}`")

        # Backtick / fence balance
        in_fence = False
        for idx, ln in enumerate(lines, 1):
            if ln.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence and ln.count("`") % 2 != 0:
                errors.append(f"{rel}:{idx}: unbalanced backticks")
        if in_fence:
            errors.append(f"{rel}: unclosed code fence")

        names.add(name_val)
        refs_by_skill[name_val] = set(
            re.findall(r"`((?:mein-[a-z0-9-]+|web-seo-security-audit))`", body)
        )
        descs[name_val] = {
            w for w in re.findall(r"[a-z0-9-]+", desc_val.lower())
            if len(w) > 2 and w not in stop
        }
        print(f"OK {dirname:26s} | {len(raw):5d} B | {len(lines):2d} lines | desc={len(desc_val):3d}c")

    # 5. Cross-references & description overlap
    for src, rset in sorted(refs_by_skill.items()):
        for target in sorted(rset):
            if target not in names:
                errors.append(f"skills/{src}/SKILL.md: broken companion skill ref `{target}`")

    sorted_names = sorted(descs.keys())
    for i in range(len(sorted_names)):
        for j in range(i + 1, len(sorted_names)):
            a, b = sorted_names[i], sorted_names[j]
            union = descs[a] | descs[b]
            overlap = len(descs[a] & descs[b]) / len(union) if union else 0.0
            if overlap >= 0.50:
                errors.append(f"description collision ({overlap:.2f}): {a} <-> {b}")
            elif overlap >= 0.35:
                warnings.append(f"description overlap ({overlap:.2f}): {a} <-> {b}")

    # 6. Secret scan across tracked text files
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            rel = os.path.relpath(fp, ROOT)
            if rel == os.path.join("scripts", "validate.py"):
                continue
            try:
                content = open(fp, encoding="utf-8").read()
            except UnicodeDecodeError:
                continue
            if SECRET_RE.search(content):
                errors.append(f"{rel}: potential secret or private key detected")

    # 7. Shell syntax check on install.sh
    install_sh = os.path.join(ROOT, "install.sh")
    if os.path.isfile(install_sh) and shutil.which("bash"):
        res = subprocess.run(["bash", "-n", install_sh], capture_output=True, text=True)
        if res.returncode != 0:
            errors.append(f"install.sh: bash -n failed: {res.stderr.strip()}")

    for w in warnings:
        print("WARN:", w)
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1

    print(f"\nPASS: validated {len(names)} skills, manifests, router rules, and scripts (0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
