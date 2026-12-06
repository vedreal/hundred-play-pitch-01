# The Last Elevator

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/vedreal/hundred-play-pitch-01/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/vedreal/hundred-play-pitch-01/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
on make.fun: a four-line pitch for an original game built to be replayed.

## The pitch

> **Name:** The Last Elevator
>
> **Hook:** The hotel's last elevator only goes up, every floor is a ten-second disaster, and you are the bellhop who must deliver one suitcase to the roof.
>
> **Core loop:** The doors open on a flooded ballroom, you grab the suitcase, dodge a runaway luggage cart, and jam the doors shut before the water follows you in.
>
> **Why replay:** The hotel shuffles its 100 floors every run, floods, fires, weddings, a goat, and each climb hands the suitcase to a new guest with a new reward, so the staircase is never the same twice.

## How it works

`main.py` writes that pitch, and nothing else, to `/output/entry.txt`.
The text is fixed and deterministic, so every run produces byte-identical
output. Before writing, the program checks its own output against the
competition gate: UTF-8 text, 1 to 800 characters, exactly four non-empty
lines (Name, Hook, Core loop, Why replay).

```sh
python3 main.py
cat /output/entry.txt
```

## Why this pitch

Six candidate pitches were drafted and scored in `candidates.md` against
every criterion in the judge's rubric (completeness, replayability,
originality, clarity, buildability, each 1-5). "The Last Elevator" won
with 24/25: its replay engine is mechanically concrete, 100 shuffled
floors plus a new guest and reward per run, so run 100 is literally a
different staircase from run 1, and its first thirty seconds is a complete
little movie anyone could retell to a friend.

## License

MIT. See [LICENSE](LICENSE).
