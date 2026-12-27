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
    r"AIza[0-9A-Za-z_-]{35}|glpat-[A-Za-z0-9_-]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|"
    r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY)"
)
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
SKILL_REF_RE = re.compile(r"`((?:mein|web)-[a-z0-9-]+)`")
MD_LOCAL_REF_RE = re.compile(r"\]\((?:\./)?references/([^)#\s]+)(?:#[^)\s]*)?\)")
BT_LOCAL_REF_RE = re.compile(r"`(?:\./)?references/([^`#\s]+)(?:#[^`\s]*)?`")
CROSS_SKILL_REF_RE = re.compile(
    r"(?:\]\(|`)([^`)\s]*?(?:\.\./|[a-z0-9-]+/)references/[a-z0-9][a-z0-9._-]*\.md(?:#[^`)\s]*)?)(?:\)|`)"
)
TOC_HEADING_RE = re.compile(r"(?im)^#{1,3}\s+(?:contents|table of contents|toc)\b")
CHANGELOG_VER_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.M)

MAX_SKILL_BYTES = 20_000
WARN_SKILL_BYTES = 10_000
MAX_SKILL_LINES = 500
MAX_REF_BYTES = 25_000
WARN_REF_BYTES = 16_000
MAX_REF_LINES = 600
WARN_REF_TOC_LINES = 80
MAX_RULE_BYTES = 24_000
WARN_RULE_BYTES = 2_500
MAX_DESC_CHARS = 1024
WARN_DESC_CHARS = 500
WARN_LINE_CHARS = 400


def parse_frontmatter(text: str, rel: str, errors: list[str]) -> tuple[dict[str, object], str, int]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        errors.append(f"{rel}: missing YAML frontmatter")
        return {}, text, 1
    fm_text, body = m.group(1), m.group(2)
    body_start_line = text[: m.start(2)].count("\n") + 1
    data: dict[str, object] = {}
    meta: dict[str, str] = {}
    desc_lines: list[str] = []
    block_key: str | None = None

    for lineno, raw_line in enumerate(fm_text.splitlines(), 2):
        if not raw_line.strip():
            continue
        if raw_line.startswith("  "):
            if block_key == "metadata":
                k, sep, v = raw_line.strip().partition(":")
                if not sep:
                    errors.append(f"{rel}:{lineno}: malformed metadata entry")
                    continue
                meta[k.strip()] = v.strip()
            elif block_key == "description":
                desc_lines.append(raw_line.strip())
                data["description"] = " ".join(desc_lines)
            elif block_key == "description_skip":
                continue
            else:
                errors.append(f"{rel}:{lineno}: unexpected indented frontmatter line")
            continue

        block_key = None
        k, sep, v = raw_line.partition(":")
        if not sep:
            errors.append(f"{rel}:{lineno}: malformed frontmatter entry")
            continue
        key = k.strip()
        val = v.strip()
        if key not in ALLOWED_TOP_KEYS:
            errors.append(f"{rel}:{lineno}: disallowed top-level frontmatter key '{key}'")
        if key == "metadata":
            block_key = "metadata"
            data["metadata"] = meta
        elif key == "description":
            if val.startswith("|"):
                errors.append(f"{rel}:{lineno}: description must not use literal '|' block")
                block_key = "description_skip"
            elif val in (">", ">-"):
                block_key = "description"
                desc_lines = []
                data["description"] = ""
            elif val.startswith("'") and val.endswith("'") and len(val) >= 2:
                inner = val[1:-1]
                if "'" in inner:
                    errors.append(f"{rel}:{lineno}: unescaped single quote inside description")
                data[key] = inner
            else:
                data[key] = val.strip('"')
        else:
            data[key] = val

    return data, body, body_start_line


def strip_code_fences(text: str) -> str:
    out: list[str] = []
    in_fence = False
    for ln in text.splitlines():
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else ln)
    return "\n".join(out)


def check_markdown_body(
    body: str,
    rel: str,
    start_lineno: int,
    errors: list[str],
    warnings: list[str],
) -> None:
    in_fence = False
    for offset, ln in enumerate(body.splitlines()):
        lineno = start_lineno + offset
        stripped = ln.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if ln.count("`") % 2 != 0:
            errors.append(f"{rel}:{lineno}: unbalanced backticks")
        if not stripped.startswith("|") and len(ln) > WARN_LINE_CHARS:
            warnings.append(
                f"{rel}:{lineno}: prose line is {len(ln)} chars (> {WARN_LINE_CHARS})"
            )
    if in_fence:
        errors.append(f"{rel}: unclosed code fence")


def check_cross_skill_ref_links(body_no_fences: str, rel: str, errors: list[str]) -> None:
    for match in CROSS_SKILL_REF_RE.findall(body_no_fences):
        if any(ch in match for ch in "<>*"):
            continue
        errors.append(
            f"{rel}: cross-skill/traversal references/ link '{match}' not allowed; "
            "reference the companion skill slug only"
        )


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    plugin_name = "mein-suite"

    # 1. Antigravity plugin.json
    agy_path = os.path.join(ROOT, "plugin.json")
    try:
        agy = json.load(open(agy_path, encoding="utf-8"))
        if agy.get("name") != "mein-suite":
            errors.append(f"plugin.json: expected name 'mein-suite', got {agy.get('name')!r}")
        else:
            plugin_name = agy["name"]
        extra = set(agy.keys()) - ALLOWED_AGY_MANIFEST_KEYS
        if extra:
            errors.append(f"plugin.json: unknown keys {sorted(extra)}")
    except Exception as exc:
        errors.append(f"plugin.json: invalid JSON ({exc})")

    # 2. Claude Code .claude-plugin/plugin.json + CHANGELOG.md sync
    cc_path = os.path.join(ROOT, ".claude-plugin", "plugin.json")
    cc_version = ""
    try:
        cc = json.load(open(cc_path, encoding="utf-8"))
        if cc.get("name") != "mein-suite":
            errors.append(f".claude-plugin/plugin.json: unexpected name {cc.get('name')!r}")
        if cc.get("skills") != "./skills":
            errors.append(".claude-plugin/plugin.json: skills must be './skills'")
        cc_version = str(cc.get("version", "")).strip()
        if not SEMVER_RE.fullmatch(cc_version):
            errors.append(f".claude-plugin/plugin.json: invalid semver version {cc_version!r}")
    except Exception as exc:
        errors.append(f".claude-plugin/plugin.json: invalid JSON ({exc})")

    changelog_path = os.path.join(ROOT, "CHANGELOG.md")
    if cc_version and os.path.isfile(changelog_path):
        cl_text = open(changelog_path, encoding="utf-8").read()
        cl_match = CHANGELOG_VER_RE.search(cl_text)
        if cl_match and cl_match.group(1) != cc_version:
            warnings.append(
                f".claude-plugin/plugin.json version ({cc_version}) != "
                f"latest CHANGELOG.md entry ({cl_match.group(1)})"
            )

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
        elif len(rules_raw) > WARN_RULE_BYTES:
            warnings.append(
                f"rules/AGENTS.md: {len(rules_raw)} bytes > {WARN_RULE_BYTES} byte soft budget"
            )
        check_markdown_body(rules_text, "rules/AGENTS.md", 1, errors, warnings)

    # 4. Skills and references/
    skill_dirs = sorted(glob.glob(os.path.join(ROOT, "skills", "*")))
    if not skill_dirs:
        errors.append("skills/: no skill directories found")

    names: set[str] = set()
    refs_by_file: dict[str, set[str]] = {}
    descs: dict[str, set[str]] = {}
    non_skill_tokens = {plugin_name}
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
        elif len(raw) > WARN_SKILL_BYTES:
            warnings.append(f"{rel}: {len(raw)} bytes > {WARN_SKILL_BYTES} byte soft budget")
        if len(lines) >= MAX_SKILL_LINES:
            errors.append(f"{rel}: {len(lines)} lines >= {MAX_SKILL_LINES} line cap")

        fm, body, body_start_line = parse_frontmatter(text, rel, errors)
        name_val = str(fm.get("name", ""))
        desc_val = str(fm.get("description", ""))
        meta_val = fm.get("metadata")
        ver_val = ""
        if isinstance(meta_val, dict):
            ver_val = str(meta_val.get("version", "")).strip().strip("'\"")

        if name_val != dirname:
            errors.append(f"{rel}: name '{name_val}' != directory '{dirname}'")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name_val) or len(name_val) > 64:
            errors.append(f"{rel}: invalid name '{name_val}'")
        if not SEMVER_RE.fullmatch(ver_val):
            errors.append(f"{rel}: metadata.version missing or not semver ({ver_val!r})")
        if not desc_val or len(desc_val) > MAX_DESC_CHARS:
            errors.append(f"{rel}: invalid description length ({len(desc_val)})")
        elif len(desc_val) > WARN_DESC_CHARS:
            warnings.append(f"{rel}: description is {len(desc_val)} chars (> {WARN_DESC_CHARS})")
        if "Use when" not in desc_val:
            errors.append(f"{rel}: description missing 'Use when' trigger clause")
        if rules_text and f"`{name_val}`" not in rules_text:
            errors.append(f"rules/AGENTS.md: missing router entry for `{name_val}`")

        check_markdown_body(body, rel, body_start_line, errors, warnings)
        body_no_fences = strip_code_fences(body)
        check_cross_skill_ref_links(body_no_fences, rel, errors)

        names.add(name_val)
        refs_by_file[rel] = set(SKILL_REF_RE.findall(body_no_fences)) - non_skill_tokens
        descs[name_val] = {
            w for w in re.findall(r"[a-z0-9-]+", desc_val.lower())
            if len(w) > 2 and w not in stop
        }
        print(
            f"OK {dirname:26s} | {len(raw):5d} B | {len(lines):3d} lines | "
            f"v{ver_val or '?':6s} | desc={len(desc_val):3d}c"
        )

        # Validate skills/<name>/references/*.md (1 level deep)
        ref_dir = os.path.join(sd, "references")
        existing_refs: set[str] = set()
        if os.path.isdir(ref_dir):
            for entry in sorted(os.listdir(ref_dir)):
                ep = os.path.join(ref_dir, entry)
                erel = os.path.relpath(ep, ROOT)
                if os.path.isdir(ep):
                    errors.append(
                        f"{erel}: nested directory not allowed (references/ must be 1 level deep)"
                    )
                elif entry.endswith(".md"):
                    existing_refs.add(entry)
                else:
                    warnings.append(f"{erel}: unexpected non-markdown file in references/")

        referenced_refs: set[str] = set()
        raw_local_refs = set(MD_LOCAL_REF_RE.findall(body_no_fences)) | set(
            BT_LOCAL_REF_RE.findall(body_no_fences)
        )
        for subpath in sorted(raw_local_refs):
            if any(ch in subpath for ch in "<>*"):
                continue
            if "/" in subpath:
                errors.append(
                    f"{rel}: nested reference path 'references/{subpath}' "
                    "(references/ must be 1 level deep)"
                )
                continue
            target_fp = os.path.join(ref_dir, subpath)
            if not os.path.isfile(target_fp):
                errors.append(f"{rel}: broken reference link 'references/{subpath}'")
            else:
                referenced_refs.add(subpath)

        for orphan in sorted(existing_refs - referenced_refs):
            warnings.append(
                f"skills/{dirname}/references/{orphan}: orphan reference not linked from SKILL.md"
            )

        for fn in sorted(existing_refs):
            rfp = os.path.join(ref_dir, fn)
            rrel = os.path.relpath(rfp, ROOT)
            rraw = open(rfp, "rb").read()
            rtext = rraw.decode("utf-8")
            rlines = rtext.splitlines()
            rno_fences = strip_code_fences(rtext)

            if len(rraw) >= MAX_REF_BYTES:
                errors.append(f"{rrel}: {len(rraw)} bytes >= {MAX_REF_BYTES} byte cap")
            elif len(rraw) > WARN_REF_BYTES:
                warnings.append(f"{rrel}: {len(rraw)} bytes > {WARN_REF_BYTES} byte soft budget")
            if len(rlines) >= MAX_REF_LINES:
                errors.append(f"{rrel}: {len(rlines)} lines >= {MAX_REF_LINES} line cap")
            if len(rlines) > WARN_REF_TOC_LINES and not TOC_HEADING_RE.search(rno_fences):
                warnings.append(
                    f"{rrel}: {len(rlines)} lines (> {WARN_REF_TOC_LINES}) without Contents/ToC heading"
                )

            check_markdown_body(rtext, rrel, 1, errors, warnings)
            check_cross_skill_ref_links(rno_fences, rrel, errors)
            ref_local_links = set(MD_LOCAL_REF_RE.findall(rno_fences)) | set(
                BT_LOCAL_REF_RE.findall(rno_fences)
            )
            for subpath in sorted(ref_local_links):
                if any(ch in subpath for ch in "<>*"):
                    continue
                if "/" in subpath:
                    errors.append(
                        f"{rrel}: nested reference path 'references/{subpath}' "
                        "(references/ must be 1 level deep)"
                    )
                    continue
                if not os.path.isfile(os.path.join(ref_dir, subpath)):
                    errors.append(f"{rrel}: broken reference link 'references/{subpath}'")

            refs_by_file[rrel] = set(SKILL_REF_RE.findall(rno_fences)) - non_skill_tokens
            print(f"   ref {fn:36s} | {len(rraw):5d} B | {len(rlines):3d} lines")

    # 5. Bidirectional rules/AGENTS.md sync, companion cross-references & description overlap
    if rules_text:
        router_refs = set(SKILL_REF_RE.findall(strip_code_fences(rules_text))) - non_skill_tokens
        for stale in sorted(router_refs - names):
            errors.append(f"rules/AGENTS.md: stale/unknown skill entry `{stale}`")

    for src_rel, rset in sorted(refs_by_file.items()):
        for target in sorted(rset):
            if target not in names:
                errors.append(f"{src_rel}: broken companion skill ref `{target}`")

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

    print(
        f"\nPASS: validated {len(names)} skills, references, manifests, "
        "router rules, and scripts (0 errors)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
