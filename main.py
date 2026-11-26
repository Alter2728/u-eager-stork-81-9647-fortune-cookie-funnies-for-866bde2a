"""Revision note: replaced the familiar past-self 'stranger' setup with the concrete engineer ritual of git-blame, and moved the sting to the final phrase 'the week you felt clever' so the joke lands on the last words while keeping the fortune-cookie prophecy voice."""

import os

TEXT = "You will git-blame today's culprit and find your name waiting there, from the week you felt clever."

assert isinstance(TEXT, str)
assert TEXT == TEXT.strip()
assert "\n" not in TEXT and "\r" not in TEXT
assert 1 <= len(TEXT) <= 120

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
