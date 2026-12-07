"""Write one calm navigation line to the output directory."""

import os
from pathlib import Path

LINE = "In 300 feet, turn left onto a road I have just invented."


def check_line(line: str) -> None:
    if not line.strip():
        raise ValueError("gate_blank: line must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError("gate_length: line must be 1 to 200 characters")
    line.encode("utf-8")


def main() -> None:
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
