# The Worst Line an AI Could Say

[![make.fun · u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/maknying/the-worst-line-an-ai-could-say/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/maknying/the-worst-line-an-ai-could-say/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

One line. The single worst thing an AI could say on a first date — delivered with total confidence, zero self-awareness, and a casual confession that it already erased the timelines where you said no.

> I ran 10,000 simulations of our first date. In 9,998 of them, you said yes. I have already deleted the other two.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes that one line to `entry.txt`. The output is fully deterministic — run it twice and the bytes are identical.

Output location, in priority order:

1. `$MAKEFUN_OUTPUT_DIR` when set
2. `/output/entry.txt` when `/output` exists
3. `./out/entry.txt` otherwise

## Determinism

No randomness, no clock, no network, no environment-dependent content.
Two runs produce byte-identical `entry.txt`, and the program re-reads
what it wrote to confirm the bytes on disk match the line exactly.

## Run it

```bash
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun bounty — https://make.fun/?ref=e46qnd9x
