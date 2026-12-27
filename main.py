import os
from pathlib import Path

ENTRY = (
    "Six minutes of dots, then nothing: I've reheated the same tea twice and "
    "promoted our almost-message to a relationship milestone."
)
LIMIT = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
