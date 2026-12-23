#!/usr/bin/env python3
"""
Incremental, non-destructive upstream rule sync for talltze/rules.

Design goals:
- Never overwrite or delete existing hand-written rules or Chinese section comments.
- Respect rules explicitly commented out by the user (e.g. `# DOMAIN,challenges.cloudflare.com`).
- Skip upstream domains already covered by an existing DOMAIN-SUFFIX or DOMAIN-KEYWORD.
- Respect cross-file `dedupe_against` lists (e.g. `google` won't pull `gemini` / `youtube` rules).
- Append genuinely new rules under `# === Upstream Sync (自动同步新增) ===`.
"""

from __future__ import annotations

import datetime
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG_PATH = pathlib.Path(__file__).resolve().parent / "sync_config.json"
SYNC_HEADER = "# === Upstream Sync (自动同步新增) ==="
UPDATED_RE = re.compile(r"^(#\s*UPDATED:\s*)\d{4}-\d{2}(?:-\d{2})?\s*$", re.MULTILINE)


def normalize_rule(line: str, allowed_types: set[str]) -> tuple[str, str, str] | None:
    """Parse a Loon/Clash classical rule line -> (rule_type, value, canonical_line)."""
    raw = line.strip()
    if not raw or raw.startswith("#") or raw.startswith("//") or raw.startswith(";"):
        return None
    parts = [p.strip() for p in raw.split(",")]
    if len(parts) < 2:
        return None
    rtype = parts[0].upper()
    if rtype not in allowed_types:
        return None
    val = parts[1].strip()
    if not val:
        return None
    if rtype in {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"}:
        val = val.lower().rstrip(".")
        canonical = f"{rtype},{val}"
    elif rtype in {"IP-CIDR", "IP-CIDR6", "IP-ASN"}:
        extra = [p for p in parts[2:] if p.lower() == "no-resolve"]
        canonical = f"{rtype},{val},no-resolve" if extra or rtype in {"IP-CIDR", "IP-CIDR6", "IP-ASN"} else f"{rtype},{val}"
    else:
        canonical = f"{rtype},{val}"
    return rtype, val, canonical


def extract_rules_from_text(text: str, allowed_types: set[str]) -> tuple[set[str], set[str], set[str], set[str]]:
    """Return (exact_canonical, suffixes, keywords, commented_out_canonical)."""
    exact: set[str] = set()
    suffixes: set[str] = set()
    keywords: set[str] = set()
    commented: set[str] = set()

    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            uncommented = stripped.lstrip("#").strip()
            parsed = normalize_rule(uncommented, allowed_types)
            if parsed:
                commented.add(parsed[2])
            continue
        parsed = normalize_rule(stripped, allowed_types)
        if not parsed:
            continue
        rtype, val, canonical = parsed
        exact.add(canonical)
        if rtype == "DOMAIN-SUFFIX":
            suffixes.add(val)
        elif rtype == "DOMAIN-KEYWORD":
            keywords.add(val)

    return exact, suffixes, keywords, commented


def is_covered(rtype: str, val: str, canonical: str, exact: set[str], suffixes: set[str], keywords: set[str]) -> bool:
    if canonical in exact:
        return True
    if rtype in {"DOMAIN", "DOMAIN-SUFFIX"}:
        if val in suffixes:
            return True
        labels = val.split(".")
        for i in range(1, len(labels)):
            parent = ".".join(labels[i:])
            if parent in suffixes:
                return True
        for kw in keywords:
            if kw in val:
                return True
    return False


def fetch_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "talltze-rules-sync/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")


def main() -> int:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    allowed_types = set(cfg["allowed_types"])
    global_exclude = set(cfg.get("global_exclude", []))
    rules_cfg = cfg["rules"]

    # Pre-load all existing local rule files for cross-file deduplication
    file_cache: dict[str, tuple[set[str], set[str], set[str], set[str]]] = {}
    for p in ROOT.iterdir():
        if p.is_file() and not p.name.startswith("."):
            file_cache[p.name] = extract_rules_from_text(p.read_text(encoding="utf-8"), allowed_types)

    today_ym = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m")
    summary_lines: list[str] = []
    total_added = 0

    for filename, spec in rules_cfg.items():
        target = ROOT / filename
        if not target.exists():
            print(f"[WARN] Skipping missing file: {filename}", file=sys.stderr)
            continue

        content = target.read_text(encoding="utf-8")
        exact, suffixes, keywords, commented = file_cache[filename]
        exclude_types = set(spec.get("exclude_types", []))

        # Combine coverage from self + dedupe_against files
        cov_exact = set(exact) | commented | global_exclude
        cov_suffixes = set(suffixes)
        cov_keywords = set(keywords)
        for other in spec.get("dedupe_against", []):
            if other in file_cache:
                o_exact, o_suffixes, o_keywords, _ = file_cache[other]
                cov_exact |= o_exact
                cov_suffixes |= o_suffixes
                cov_keywords |= o_keywords

        candidates: list[tuple[str, str, str]] = []
        seen_candidates: set[str] = set()

        for url in spec.get("sources", []):
            try:
                upstream_text = fetch_url(url)
            except (urllib.error.URLError, TimeoutError) as exc:
                print(f"[WARN] Failed to fetch {url}: {exc}", file=sys.stderr)
                continue

            for line in upstream_text.splitlines():
                parsed = normalize_rule(line, allowed_types)
                if not parsed:
                    continue
                rtype, val, canonical = parsed
                if rtype in exclude_types or canonical in seen_candidates:
                    continue
                if is_covered(rtype, val, canonical, cov_exact, cov_suffixes, cov_keywords):
                    continue
                seen_candidates.add(canonical)
                candidates.append((rtype, val, canonical))

        # Prune newly discovered DOMAINs that are already covered by newly discovered DOMAIN-SUFFIXes
        new_suffixes = {val for rtype, val, _ in candidates if rtype == "DOMAIN-SUFFIX"}
        final_new: list[str] = []
        for rtype, val, canonical in candidates:
            if rtype == "DOMAIN" and is_covered(rtype, val, canonical, set(), new_suffixes, set()):
                continue
            final_new.append(canonical)

        if not final_new:
            continue

        final_new.sort()
        total_added += len(final_new)

        updated_content = UPDATED_RE.sub(rf"\g<1>{today_ym}", content)
        if not updated_content.endswith("\n"):
            updated_content += "\n"

        if SYNC_HEADER in updated_content:
            updated_content += "\n".join(final_new) + "\n"
        else:
            updated_content += f"\n{SYNC_HEADER}\n" + "\n".join(final_new) + "\n"

        target.write_text(updated_content, encoding="utf-8")

        preview = ", ".join(f"`{r}`" for r in final_new[:5])
        if len(final_new) > 5:
            preview += f" 等共 **{len(final_new)}** 条"
        summary_lines.append(f"- **`{filename}`** (+{len(final_new)}): {preview}")

    summary_path = ROOT / "scripts" / ".last_sync_summary.md"
    if summary_lines:
        body = (
            f"本次上游增量同步共发现 **{total_added}** 条未被现有规则覆盖的新规则：\n\n"
            + "\n".join(summary_lines)
            + "\n\n> 现有手写规则、分类注释与注释掉的可选项均保持原样，请确认无误后合并。\n"
        )
        summary_path.write_text(body, encoding="utf-8")
        print(body)
    else:
        if summary_path.exists():
            summary_path.unlink()
        print("No new upstream rules found.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
