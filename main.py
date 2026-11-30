#!/usr/bin/env python3
"""Fortune in One Breath — make.fun bounty entry.

Writes one line of fortune-cookie wisdom for a human living in 2026
to /output/entry.txt. The pick is a contrast between what the
algorithm knows about you and what only you know about yourself:
habits are observable, hopes are not, and the hopes are the part
worth listening to.

Usage:
    python3 main.py                  # write the line to /output/entry.txt
    python3 main.py --dest out.txt   # write it somewhere else instead
    python3 main.py --self-test      # check the line against the gate
"""

import argparse
import hashlib
import sys
from pathlib import Path

# The line. 58 characters, 58 bytes, one sentence, no padding.
PICK = "The algorithm knows your habits; only you know your hopes."

# Every line drafted for this bounty, in the order written. Each was
# weighed pairwise against the judge brief, most important first:
# a real single-sentence fortune for 2026, then wisdom that holds a
# week later, then memorability (rhythm, image, turn of phrase),
# then speaking to screens, speed and uncertainty, then generous
# counsel rather than a scolding or a slogan. The notes say why
# each one lost to the pick. All are gate-clean: 1-80 characters.
CONTENDERS = (
    # PICK. The sharpest contrast in the set: the algorithm owns the
    # observable half of you (habits) and you own the inward half
    # (hopes). Speaks directly to 2026 screens, stays true for years,
    # and counsels instead of scolding. Short enough to keep in a
    # wallet, and unlike the crowded "feed will wait" family it says
    # something no other entry in the field says.
    "The algorithm knows your habits; only you know your hopes.",
    # Closest rival. Ties the bounty title to a paradox (the fastest
    # way to slow down) and is warm counsel. Loses because "take a
    # deep breath" is familiar advice; the pick's contrast is fresher.
    "A single deep breath is still the fastest way to slow down.",
    # Tender and specific ("one ordinary Tuesday"), wise about
    # uncertainty, generous. Loses because it says nothing about
    # screens or speed; the pick names the 2026 condition directly.
    "The future arrives one ordinary Tuesday at a time; meet it rested.",
    # Strongest concrete image in the set (a real sunset versus a
    # video of one) with a clean twist. Loses because "Do not trade"
    # opens as a scolding imperative; the pick counsels, it does not
    # forbid.
    "Do not trade a real sunset for a video of one; both end, one is yours.",
    # Warm, concrete, unmistakably 2026 (a notification, a knock).
    # Loses because it is a pleasant observation more than wisdom;
    # it tells the reader nothing they can carry into next week.
    "The best notification you will get today is a knock on your door.",
    # A good twist (the screen remembers everything except the day
    # lived well) but it reads as a rebuke of screen time, and the
    # field is already full of screen-rebuke lines.
    "The screen remembers everything except the day you lived well.",
    # Classic fortune-cookie shape and a true image, but the garden
    # metaphor is the most used image in fortune writing; the pick's
    # algorithm contrast is more 2026 and more memorable.
    "Your attention is a garden: whatever you water daily is what grows.",
    # Short, generous, fortune-like. Loses because it is advice
    # without an image: nothing in it stays after one reading.
    "Leave one hour unplanned; that is where your life happens.",
    # Lovely and quiet, but it never names what makes the hour
    # quiet worth having; it hints at the insight instead of
    # stating it, so it loses head-to-head to the pick's stated one.
    "The quietest hour of your day is the one that belongs to you.",
    # Wise about uncertainty and well turned, but the wall/door
    # metaphor is a familiar self-help shape with no 2026 anchor.
    "Uncertainty is not a wall; it is the door you have not opened yet.",
    # True and calm, but abstract: "the quiet choice" never becomes
    # a scene or an object the reader can picture a week later.
    "When the world shouts, the quiet choice is still yours to make.",
    # The "your life is not content" turn is sharp, but the second
    # half ("no one is waiting for the next episode") leans on a
    # scolding tone the brief ranks below generous counsel.
    "Your life is not content; no one is waiting for the next episode.",
    # A neat paradox about speed, but it reads as a travel proverb
    # and never touches screens or the uncertainty of 2026 life.
    "Speed is not the same as arrival; walk the last mile slowly.",
    # Generous and forward-looking, but plain: no image, no turn of
    # phrase, nothing that would make a reader keep the slip.
    "Plant something today that your future self will thank you for.",
)

DEFAULT_DEST = Path("/output/entry.txt")


def gate_ok(line: str) -> bool:
    """The bounty gate: 1-80 UTF-8 characters, one line, not blank."""
    if not line or len(line) > 80:
        return False
    if line.strip() != line or "\n" in line or "\r" in line:
        return False
    return True


def emit_line(dest: Path) -> str:
    """Write the chosen line to dest, exactly, no trailing newline."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(PICK, encoding="utf-8")
    return dest.read_text(encoding="utf-8")


def self_check() -> int:
    """Verify the pick against the gate and report its fingerprint."""
    contenders_ok = (
        len(CONTENDERS) == 14
        and len(set(CONTENDERS)) == len(CONTENDERS)
        and all(gate_ok(c) for c in CONTENDERS)
    )
    ok = gate_ok(PICK) and PICK in CONTENDERS and contenders_ok
    digest = hashlib.sha256(PICK.encode("utf-8")).hexdigest()
    print(f"line: {PICK}")
    print(f"chars: {len(PICK)}  bytes: {len(PICK.encode('utf-8'))}")
    print(f"sha256: {digest}")
    print(f"contenders: {len(CONTENDERS)} distinct, all gate-clean: {contenders_ok}")
    print(f"gate: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def parse_args(argv) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dest",
        type=Path,
        default=DEFAULT_DEST,
        help="where to write the line (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="check the line against the gate instead of writing it",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if args.self_test:
        return self_check()
    if not gate_ok(PICK):
        print("picked line fails the gate; refusing to write", file=sys.stderr)
        return 1
    written = emit_line(args.dest)
    if written != PICK:
        print("round-trip mismatch; refusing to report success", file=sys.stderr)
        return 1
    print(f"wrote {len(PICK)} chars to {args.dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
