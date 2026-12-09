# Late Again: The One-Line Excuse-Off

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=late-again-excuse-off)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/arsalive-dot/late-again-excuse-off/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=late-again-excuse-off)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/arsalive-dot/late-again-excuse-off/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=late-again-excuse-off)

A [make.fun](https://make.fun) bounty entry: a small program that writes the
funniest single excuse for arriving late — one sentence, under 140 characters —
to `/output/entry.txt`.

## The line

> Sorry I'm late — my neighbour's parrot learned my doorbell, rang it 40 times,
> and I spent an hour apologising to a very confused postman.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` via a temporary file and an atomic rename, then sets the
file mode to 644. The output is byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
