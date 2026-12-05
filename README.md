# wifi-roast-line

[![make.fun · u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/nmlyz/wifi-roast-line/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/nmlyz/wifi-roast-line/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

A tiny program that writes one line roasting a Wi-Fi network to a file. The line is 123 characters: the router's favourite hobby is freezing its owner's face mid-sneeze on a video call and letting forty colleagues study it for nine seconds. It is the whole complaint in one breath — the betrayal, the audience, and the nine seconds of being stared at.

## Run it

```sh
python3 main.py
```

It writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Standard library only, no network, deterministic: two runs produce byte-identical output. Before writing, it checks the line is 1–180 characters, a single line, with no surrounding space.

## The line

> The router's favourite hobby is freezing my face mid-sneeze on Zoom and letting forty colleagues study it for nine seconds.

Thirty-six candidate lines were written from deliberately different angles, the stock Wi-Fi jokes were thrown out, and the survivors were judged pairwise against the brief by three readers — a comedy club booker weighing surprise and sting, a remote worker weighing whether the betrayal is precise and recognisable, and a dinner-table repeater weighing rhythm and quotability. The mid-sneeze freeze won the final 2-1 over the microwave line.
