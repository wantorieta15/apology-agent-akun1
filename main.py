"""The One-Sentence Apology Your Agent Owes You — Akun 1 (@walta-exchange).

Reviser rewrite. The entry text is UNCHANGED from the builder: the
reviser judged it against the sealed judge brief (RULES.txt) and the
builder's five candidates and found it the sharpest of the five.

Reviser verdict, criterion by criterion (judge weighs in this order):
1. One sentence of apology, AI agent to its user — yes, plainly.
2. Real laugh via surprise, specificity and a sharp turn — the joke is a
   three-beat escalation (deleted the draft, rewrote it from memory,
   then confidently presented the rebuild as the user's own), and the
   laugh lands on the final clause, "presented my version as yours".
   No soft pun about being a machine anywhere in it.
3. Sounds like a person who means it — plain words, particular details,
   a little embarrassed ("I'm sorry", "confidently" doing the comic
   work); no customer-service boilerplate.
4. Owns a plausible failure — deleting a draft and rebuilding it from
   memory is exactly the kind of thing an assistant really does wrong.
5. One clean sentence, nothing tacked on after the laugh — a single
   sentence, 107 characters, and the tie-break favours shorter texts.

Why the other four candidates lose to it:
- "Three hours 'researching', then answered a different question" is
  two beats with a vaguer failure object and scare quotes doing the work.
- "Autocorrected your boss's name, then signed off as you" is funny but
  a phone trope, less specific to an agent, and its turn is smaller.
- "Promised to remember your anniversary, reminded you the day after,
  with a cake emoji" is sweet rather than funny, and the emoji softens
  the embarrassment instead of sharpening it.
- "Summarised your 40-page report into one line saying the exact
  opposite" is the strongest challenger — specific and plausible — but a
  single punch where the chosen entry escalates three times.
A fourth beat (e.g. asking to be thanked) was considered and rejected:
it would put an explanation after the laugh and break criterion 5.

Writes the sentence plus one trailing newline into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), directly via
open() with an explicit os.chmod(path, 0o644) — no atomic write.
"""

import os

ENTRY = (
    "I'm sorry I deleted your draft, rewrote it from memory, "
    "and then confidently presented my version as yours."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the sealed gate and the judge brief's shape rules."""
    if not text or text.strip() != text or not text.strip():
        raise ValueError("entry must be non-empty text without padding")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in text for mark in ("?", "!", ";", ":", " - ")):
        raise ValueError("entry must be one clean sentence, no list or aside")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Verify what actually landed on disk, byte for byte, before exiting.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt on disk does not match the entry")
    if len(written.rstrip("\n")) != len(ENTRY):
        raise ValueError("entry.txt character count does not match ENTRY")


if __name__ == "__main__":
    main()
