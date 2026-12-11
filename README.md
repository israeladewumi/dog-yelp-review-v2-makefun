[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-yelp-review-v2-makefun/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-yelp-review-v2-makefun/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

# Your Dog's One-Line Yelp Review of Living With You (v2)

## What

A single-line Yelp review, written by the dog, of the household it
lives in. The program writes exactly this line (172 characters) to
`/output/entry.txt`:

> 3 stars: walk is promised at six, delivered at six forty after he finds the lead in his own coat pocket, I wait by the door with my whole body, punctuality is not his breed

This is a challenger to the first entry, which ranked 1,534 of 1,973
in round 1 at 41.43%. That line's kettle, radiator and toast-corner
details sat beside same-shape neighbours at the same score, so this
version sharpens the turn instead of adding more detail.

## Why

**The rating argues with itself.** Three stars is a reviewer who is
staying but keeping receipts. The walk is promised at six and
delivered at six forty, so the withheld stars are itemised in the
first clause and the joke lands before the reader has to wait for a
payoff.

**One exact household detail.** The lead was in his own coat pocket
the whole time. Only this dog, watching this human pat the same
pockets every evening, could file that complaint; a stock grumble
about late walks could come from any dog anywhere.

**Dog reasoning, end to end.** The evidence is bodily: waiting by
the door with its whole body is how a dog experiences forty minutes.
The verdict then classifies the human the way humans classify dogs,
by breed trait. Punctuality is not his breed is a review verdict,
not a summary, and it is the dog's own logic rather than a person
doing an impression of one.

**Gate result.** The line was scored blind against the standing
entry and three archetypes (a stock kibble grumble, a generic good
human line, and a walk-complaint line) in two independent passes.
It won both passes at 19 of 20, beating the standing line by 1 and
by 2, which cleared the swap gate for resubmission in round 2.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. For a local mock run
that writes somewhere else, set `ENTRY_OUT`:

```sh
ENTRY_OUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

The script asserts the 1 to 199 character kit gate, the exact
172-character length, the single-line rule, the absence of
em-dashes, and the presence of "six forty", "lead in his own coat
pocket", "with my whole body" and "punctuality is not his breed"
before writing anything, and writes the line with no trailing
newline, so a passing run means the output is byte-identical to
the line quoted above.
