#!/usr/bin/env python3
"""Minimal CLI helper to manage .claude/kb.json safely."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

KB_PATH = Path(".claude/kb.json")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def default_kb() -> dict:
    return {
        "schema_version": 1,
        "project": {
            "name": Path.cwd().name,
            "stack": [],
            "initialized_at": utc_now(),
            "last_updated": utc_now(),
        },
        "preferences": {
            "read_and_git_effort": "low",
            "coding_and_thinking_effort": "user-selected",
            "use_graphify": True,
            "use_ponytail": True,
        },
        "entries": [],
    }


def load_kb(path: Path) -> dict:
    if not path.exists():
        return default_kb()
    raw = path.read_text(encoding="utf-8-sig").strip()
    if not raw:
        return default_kb()
    return json.loads(raw)


def save_kb(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data.setdefault("project", {})["last_updated"] = utc_now()
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def cmd_init(args: argparse.Namespace) -> None:
    path = Path(args.file)
    if path.exists():
        data = load_kb(path)
        if not data.get("project", {}).get("name"):
            data.setdefault("project", {})["name"] = Path.cwd().name
        if not data.get("project", {}).get("initialized_at"):
            data.setdefault("project", {})["initialized_at"] = utc_now()
        save_kb(path, data)
        print(f"kb.json ready ({len(data.get('entries', []))} entries)")
        return
    save_kb(path, default_kb())
    print(f"Created {path}")


def cmd_add(args: argparse.Namespace) -> None:
    path = Path(args.file)
    data = load_kb(path)
    entries = data.setdefault("entries", [])
    existing_ids = {e.get("id") for e in entries}
    next_num = 1
    while f"kb-{next_num:03d}" in existing_ids:
        next_num += 1
    entry = {
        "id": f"kb-{next_num:03d}",
        "key": args.key or "",
        "content": args.content.strip(),
        "tags": [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else [],
        "created_at": utc_now(),
    }
    entries.append(entry)
    save_kb(path, data)
    print(json.dumps(entry, ensure_ascii=False))


def cmd_forget(args: argparse.Namespace) -> None:
    path = Path(args.file)
    data = load_kb(path)
    entries = data.get("entries", [])
    needle = args.query.strip().lower()
    kept = []
    removed = []
    for entry in entries:
        haystack = " ".join([
            str(entry.get("id", "")),
            str(entry.get("key", "")),
            str(entry.get("content", "")),
            " ".join(entry.get("tags", [])),
        ]).lower()
        if entry.get("id", "").lower() == needle or needle in haystack:
            removed.append(entry)
        else:
            kept.append(entry)
    data["entries"] = kept
    save_kb(path, data)
    print(f"Removed {len(removed)} entr{'y' if len(removed) == 1 else 'ies'}")
    for entry in removed:
        print(f"- {entry.get('id')}: {entry.get('content')}")


def cmd_list(args: argparse.Namespace) -> None:
    data = load_kb(Path(args.file))
    entries = data.get("entries", [])
    if args.query:
        needle = args.query.strip().lower()
        entries = [
            e for e in entries
            if needle in json.dumps(e, ensure_ascii=False).lower()
        ]
    print(json.dumps(entries, indent=2, ensure_ascii=False))


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage .claude/kb.json")
    parser.add_argument("--file", default=str(KB_PATH), help="Path to kb.json")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Ensure kb.json exists and is initialized")
    p_init.set_defaults(func=cmd_init)

    p_add = sub.add_parser("add", help="Remember a new fact or decision")
    p_add.add_argument("content", help="What to remember")
    p_add.add_argument("--key", default="", help="Optional short key/topic")
    p_add.add_argument("--tags", default="", help="Optional comma-separated tags")
    p_add.set_defaults(func=cmd_add)

    p_forget = sub.add_parser("forget", help="Delete matching entry/entries")
    p_forget.add_argument("query", help="Entry ID (e.g. kb-001) or keyword to match")
    p_forget.set_defaults(func=cmd_forget)

    p_list = sub.add_parser("list", help="List stored entries")
    p_list.add_argument("query", nargs="?", default="", help="Optional filter keyword")
    p_list.set_defaults(func=cmd_list)

    args = parser.parse_args()
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
