import os
from pathlib import Path

ENTRY = """Name: Soup for the Dead
Hook: You run the only soup kitchen that serves ghosts, and each ghost remembers exactly one meal.
Loop: In the first thirty seconds you take a ghost's order, grab its ingredients, and stir the pot before it forgets why it came.
Replay: Every night brings new ghosts with new remembered meals and one regular who recalls one more piece of his life; you return to serve him home, one bowl at a time.
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
# Gate mirror: entry must be UTF-8 text, 1-800 chars, not only whitespace.
assert 1 <= len(ENTRY) <= 800 and ENTRY.strip(), "entry.txt gate failed"
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
