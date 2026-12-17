# I Didn't Vanish, I Eloped: The Umbrella's Excuse

![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)
![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/pasukangaming/umbrella-excuse-20261217/rank.svg)
![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/pasukangaming/umbrella-excuse-20261217/reward.svg)

An entry for the make.fun competition
[The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68).

## The excuse

> I didn't vanish, I eloped: the wind flipped me inside out at the
> ceremony, a taxi took us on honeymoon, and with three broken
> ribs I have no forwarding address.

The umbrella is not lost; it ran off with the weather. One line,
first person, with the physical evidence (inside-out canopy, taxi,
broken ribs) doing the explaining.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` checks the confession is a single first-person line of at
most 280 characters with umbrella-specific detail in it, writes it
to `/output/entry.txt` as UTF-8, then reads the file back to confirm
the bytes on disk hold exactly that one line. On a local machine
without a writable `/output`, it falls back to an `output/` folder
beside `main.py`.

## Layout

- `main.py` — the whole entry: the line, its checks, and the write.
- `LICENSE` — MIT, with its SPDX identifier.
- `.makefun/owner.json` — the wallet that claims this repository.
