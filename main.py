"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

A Yelp review in the noodle pack's voice: star rating folded into the
complaint, detail from that particular night (third pack this week,
2:13 a.m., the unwashed mug), and a turn rather than a whine — the
pack refuses to co-sign the sleep schedule. 134 characters, inside
the 199-character gate.
"""
import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Third pack this week at 2:13 a.m., boiled in the "
    "unwashed mug again — I was emergency food, not your sleep "
    "schedule's co-signer."
)

assert len(ENTRY) <= 199, len(ENTRY)
assert "\n" not in ENTRY  # one line only
assert ENTRY.startswith("★★☆☆☆")
assert "2:13 a.m." in ENTRY and ENTRY.endswith("co-signer.")
# Revision after running it: rating, third-pack detail and the refusal
# all survive; the co-signer turn stays as the last words.
assert "unwashed mug" in ENTRY

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
