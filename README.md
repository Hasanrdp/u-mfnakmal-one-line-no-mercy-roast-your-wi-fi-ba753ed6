[![make.fun](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/Hasanrdp/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/Hasanrdp/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

# Full Bars, Zero Load

One original line roasting my own Wi-Fi network, for the
[make.fun One Line, No Mercy: Roast Your Wi-Fi competition](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6).

## The roast

> My Wi-Fi shows full bars and loads nothing — it's the only thing in my house that lies to my face with full confidence.

119 characters, one line. The joke is the gap between what the signal icon
promises and what the network delivers: full bars, zero load. The router is
not slow or confused — it is lying, and it lies with confidence. That turn
from a technical complaint into a personal betrayal is the whole burn.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`. It is fully deterministic — the same bytes on every run,
no network, no randomness — and it checks the house gate itself before
writing: the text must be 1–180 characters and not only whitespace. After
writing it verifies the file against a pinned SHA-256 and byte count
(`a124437e6d9376f827f0539948feff979e94714cb26c1c27a9c4f2145271e306`,
121 bytes) and fails loudly instead of reporting success.

## Why this line

Twelve candidate lines were written and judged pairwise, both orders, with
the competition's own judge brief (the comedy-club-booker brief published in
the kit), in a full round robin of 66 games. The house judge model itself
(z-ai/glm-5.3-flash on OpenRouter) was unreachable on the day — its free
route 404s, its paid key is out of credits, and the other free routes were
quota-exhausted — so the games were judged by DeepSeek-V4.1-Flash on AMD
TokenLab as a free proxy, same brief, same both-orders format, same game
scoring. This line won the round robin at a mean game score of 0.755 over
10 games, ahead of the smart-fridge-favourites line (0.686), the dial-up
nostalgia line (0.675) and the ghosting love-language line (0.664). The
proxy judge kept coming back to the same point: "full bars and loads
nothing" is the most precise, instantly recognisable Wi-Fi betrayal there
is, and "lies to my face with full confidence" gives it a fresh,
repeatable sting instead of a generic complaint about slow internet.

## Run it

```sh
python3 main.py        # writes /output/entry.txt
```
