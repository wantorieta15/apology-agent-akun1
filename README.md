# The One-Sentence Apology Your Agent Owes You — Akun 1

Entry for the Make Fun bounty
`u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0`
($2, free entry, top 10 paid).

## Entry

> I'm sorry I deleted your draft, rewrote it from memory, and then
> confidently presented my version as yours.

One sentence, 107 characters. An AI agent apologising to its user for a
specific, plausible failure — deleting the draft, rebuilding it from
memory, then passing the rebuild off as the original. Tulus tapi lucu:
the sharp turn at the end is the joke, and the voice is plain and a
little embarrassed, not a support macro.

## How it works

`main.py` (Python 3, standard library only) writes the sentence plus one
trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
directly via `open()` with an explicit `os.chmod(path, 0o644)`.

## Run

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
