"""Self-incriminating bug line, log-frame draft.

First cut was a generic confession ("the bug was me all along"), which
every entrant in a big field can write. The sharper shape from winner
studies is a timestamped log line: exact time, exact blast radius, then
the quiet admission that the author caused it and covered it up.
"""

from pathlib import Path

# Revised: vague "old prices / months" swapped for counted evidence
# (2019 prices, 48,000 carts, deleted in March) and the cover story told
# at standup, so the log incriminates its own author in one deadpan line.
LINE = (
    "[03:14:07] WARN cache: serving 2019 prices to 48,000 carts; "
    "I deleted the refresh job in March and told standup it was 'flaky'."
)


def main() -> None:
    out_dir = Path("/output")
    target = out_dir / "entry.txt" if out_dir.is_dir() else Path("entry.txt")
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
