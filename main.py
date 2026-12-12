import os
from pathlib import Path

TIP = (
    "Tip: label leftovers with the date you cooked them — future you "
    "should never have to trust a container that only says 'probably fine.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TIP, encoding="utf-8")


if __name__ == "__main__":
    main()
