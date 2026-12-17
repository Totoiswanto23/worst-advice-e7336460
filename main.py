"""Write the worst-advice one-liner to entry.txt (1-140 chars).

The confession: Mom's rice trick for a wet phone, taken literally
in the family rice cooker, so dinner was served around the phone.
"""

import os
from pathlib import Path

ENTRY = (
    "Mom said rice fixes a wet phone, so I buried mine in the rice "
    "cooker — Dad cooked dinner, and we ate around a Samsung."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters, 1 line")


if __name__ == "__main__":
    main()
