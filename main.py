#!/usr/bin/env python3
"""Write one umbrella excuse sentence (<=200 chars) to /output/entry.txt."""
import os
from pathlib import Path
LINE = "I survived a hundred drizzles for you, but that sideways gust at the bus stop asked me to be a parachute, a sail, and an alibi for your meeting all at once \u2014 I chose retirement."
def main():
    assert len(LINE) <= 200 and "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
