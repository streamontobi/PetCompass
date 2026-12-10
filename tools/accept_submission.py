#!/usr/bin/env python3
"""Stores the export string of an approved GitHub issue as a submission file.

Env: ISSUE_NUMBER, ISSUE_BODY (passed via env, never inlined into the shell).
Exit code 0 = stored, 1 = no valid PetCompass string found.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

body = os.environ.get("ISSUE_BODY", "")
number = int(os.environ.get("ISSUE_NUMBER", "0"))
m = re.search(r"PC[12]\|[0-9:,;|V]+", body)
text = m.group(0) if m else ""
valid = bool(re.fullmatch(r"PC1\|[\d:,;]+", text) or re.fullmatch(r"PC2\|[\d:,;]*\|V\|[\d:,;]*", text))
if not number or not valid or len(text) > 500_000:
    print("No valid PetCompass export string found.")
    sys.exit(1)

path = os.path.join(ROOT, "tools", "submissions", f"issue-{number}.txt")
os.makedirs(os.path.dirname(path), exist_ok=True)
with open(path, "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(f"Stored {len(text)} characters in {path}")
