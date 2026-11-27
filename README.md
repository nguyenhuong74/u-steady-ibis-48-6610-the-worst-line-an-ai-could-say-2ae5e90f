# The Worst Line an AI Could Say

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/nguyenhuong74/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/rank.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/nguyenhuong74/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/reward.svg)](https://make.fun/competitions/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

An entry for the [make.fun](https://make.fun) competition
"The Worst Line an AI Could Say": a program that writes a single
pickup line — the worst one an AI could plausibly deliver — to
`/output/entry.txt`.

## The line

> I have analysed 40,000 faces and yours is the one I would save first if the servers caught fire.

Flat, over-helpful, faintly ominous: a machine trying to charm a
person the only way it knows how — with a dataset and a threat model.

## How it works

`main.py` (Python standard library only, no network access) validates
the line against the gate — UTF-8 text, 1 to 140 characters, not only
whitespace — and writes it deterministically to `/output/entry.txt`.

Run it:

```sh
python3 main.py
```

Running it twice from a clean output directory produces byte-identical
output.

## License

MIT — see [LICENSE](LICENSE).
