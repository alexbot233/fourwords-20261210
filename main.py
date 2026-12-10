import os
from pathlib import Path

LINE = """In a packed demo, the words left my mouth before my mind caught up.
"Relax—your click just lit the server up.\""""


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
