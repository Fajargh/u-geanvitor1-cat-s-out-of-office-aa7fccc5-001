#!/usr/bin/env python3
"""Filed Under the Rug — a cat's out-of-office auto-reply.

Entry for the make.fun bounty "Cat's Out-of-Office"
(slug: u-geanvitor1-cat-s-out-of-office-aa7fccc5).

The program writes exactly one short line to ``entry.txt`` in the output
directory: the auto-reply a cat leaves running while its owner is away
on vacation.

Craft notes — why this line, and not the obvious ones:

* It opens in flat corporate auto-reply language ("Your email has been
  received ... filed"), because the comedy of an out-of-office message
  is the collision between office procedure and the creature running it.
* The procedure then goes wrong in specifically feline ways: the email
  is *sniffed* before filing, the filing cabinet is *under the rug*,
  and the follow-up policy is *pretending not to hear it* — the classic
  cat response to being called, applied to an inbox.
* It ends on the owner's return rendered the way a cat would register
  it: not a date, not a flight number, just a human coming home
  "smelling of airports". That keeps the vacation premise in frame
  without explaining it.
* Deliberately avoided, as worn out: knocking things off shelves,
  "the human is away, I'm in charge now", sleeping eighteen hours a
  day, and demands for treats. None of them is needed; the rug does
  the work.
* One sentence, one breath, no trailing explanation. The deadpan only
  lands if the cat never acknowledges that anything is unusual.
"""

import os
import sys
from pathlib import Path

# The single line this entry submits. Keep it one sentence: a second
# sentence would explain the joke, and cats do not explain themselves.
LINE = (
    "Your email has been received, sniffed, and filed under the rug "
    "— I will continue pretending not to hear it until my human "
    "returns smelling of airports."
)

# Gate limits from the competition rules: UTF-8 text, 1 to 200
# characters, not only white space. The brief additionally asks for a
# single line, so newlines are rejected here even though the sealed
# scorer would only count characters.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return ``line`` unchanged if it passes every gate check.

    Raises ValueError with a specific reason otherwise, so a bad edit
    fails loudly at build time instead of silently scoring zero.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line:
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    # Must round-trip as UTF-8; the em dash is fine, lone surrogates
    # or other unencodable code points are not.
    line.encode("utf-8").decode("utf-8")
    check_premise(line)
    return line


def check_premise(line: str) -> None:
    """Guard the brief itself, not just the gate's character count.

    The judge weighs fit to the subject and whether the voice is a cat
    rather than a generic office worker, so the line must keep its
    auto-reply framing, its feline tells, and the owner's absence —
    and must stay clear of the stale angles listed in the craft notes
    above. If a future edit drifts off-brief, this fails before the
    entry is ever written.
    """
    lowered = line.lower()
    required = {
        "email": "auto-reply framing",
        "sniffed": "a cat inspecting the message",
        "under the rug": "the filing system",
        "pretending not to hear": "the follow-up policy",
        "human returns": "the owner coming back from vacation",
    }
    for phrase, role in required.items():
        if phrase not in lowered:
            raise ValueError(f"entry lost {role}: missing {phrase!r}")
    stale = ("shelf", "shelves", "in charge", "eighteen hours",
             "18 hours", "treats", "knock")
    for phrase in stale:
        if phrase in lowered:
            raise ValueError(f"entry uses a stale angle: {phrase!r}")


def output_dir() -> Path:
    """Resolve where ``entry.txt`` belongs.

    Order: ``$MAKEFUN_OUTPUT_DIR`` if set, else ``/output`` when it
    exists (the grader's mount), else ``./output`` for local runs.
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> int:
    line = validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, written to {target})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
