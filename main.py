import os
from pathlib import Path

JOKE = (
    "My fridge orders milk before I notice we're out, my thermostat "
    "decides when I'm cold, and this morning my robot vacuum left a "
    "note saying my rent is due on the first."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
