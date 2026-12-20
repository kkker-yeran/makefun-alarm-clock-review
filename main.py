#!/usr/bin/env python3
"""Write a one-line alarm clock review (under 140 characters)."""
import argparse, os
from pathlib import Path
LINE = "2/5: Wakes me at 6am like a fire alarm with a grudge, then rents me my own sleep back in nine-minute installments."
def main():
    p = argparse.ArgumentParser(description="Write the alarm clock review entry.")
    p.add_argument("--output", default="/output/entry.txt", help="output path")
    out = Path(p.parse_args().output)
    assert LINE and "\n" not in LINE and "\r" not in LINE and "\t" not in LINE
    assert LINE.isascii() and "  " not in LINE and LINE == LINE.strip()
    assert len(LINE) < 140, f"entry is {len(LINE)} chars; must be under 140"
    assert LINE.startswith("2/5:") and LINE.endswith(".") and "grudge" in LINE
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="ascii"); os.chmod(out, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
