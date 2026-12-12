"""One loading screen tip for surviving everyday adult life.

The whole entry is the single sentence below: a small, familiar
chore, fake helpfulness up front, and one clean turn at the end.
"""

import hashlib
from pathlib import Path

# Pinned so a stray edit to the tip fails loudly instead of
# quietly shipping a different joke than the one that was judged.
EXPECTED_SHA256 = "2c265e16ec7b9ca47d60893f6856788f1188a807880efc8c0b3a666b1a94a1a2"
EXPECTED_BYTES = 94

TIP = (
    "Tip: Keep reusable bags in your car, so they can watch "
    "you buy more reusable bags at checkout."
)


def main() -> None:
    words = TIP.split()
    assert len(words) <= 25, f"tip runs long: {len(words)} words"
    assert 1 <= len(TIP) <= 160, f"tip breaks the gate: {len(TIP)} chars"
    assert TIP.count(".") == 1 and TIP.endswith("."), "one sentence only"
    assert len(TIP.encode("utf-8")) == EXPECTED_BYTES, "tip byte count drifted"
    digest = hashlib.sha256(TIP.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, "tip text drifted from the pinned hash"

    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TIP + "\n", encoding="utf-8")
    print(TIP)


if __name__ == "__main__":
    main()
