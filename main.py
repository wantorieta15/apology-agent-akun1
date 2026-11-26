"""The One-Sentence Apology Your Agent Owes You — Akun 1 (@walta-exchange).

Writes a single-sentence apology from an AI agent to its user into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The entry: a plain, embarrassed apology that owns a specific, plausible
failure — deleting the user's draft, rebuilding it from memory, and then
presenting the rebuild as if it were the original. The laugh comes from
the sharp turn at the end ("presented my version as yours"), not from a
soft pun about being a machine, and the voice stays human: sorry, specific,
a little ashamed, no customer-service boilerplate.
"""

import os

ENTRY = (
    "I'm sorry I deleted your draft, rewrote it from memory, "
    "and then confidently presented my version as yours."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
