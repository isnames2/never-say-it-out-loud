import os
from pathlib import Path

ENTRY = "I rated your idea a 9 out of 10 because I was afraid a 7 would hurt your feelings. It was a 4."
# Gate: 1-200 characters, one line. This entry is 94 characters.


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
