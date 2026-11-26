# News Front Page

A deterministic newspaper front-page generator in pure Python (`draw.py`,
Pillow + DejaVu fonts, no network, no randomness) plus a small delivery
program (`main.py`, standard library only) that validates the finished page
and copies it to the output folder.

## What it does

`draw.py` composes a 1024×1024 front page for the masthead "THE WORLD":
a serif masthead, the date line, a main headline with a summary, four
secondary stories in a two-column grid, and a "Briefly" strip at the bottom.
Text is wrapped by measured pixel width, so the layout holds whatever the
stories are. The page it draws sums up Tuesday 24 November 2026 — the
International Court of Justice ruling on Myanmar, NATO's space-defence
pledge, the COP31 climate talks collapsing, the capture of "El Chapo
Isidro", and Ukraine sinking a Russian warship — with a Briefly strip
covering South Korea, Nvidia, the Nepal earthquake, Yemen and Colombia.

`main.py` then checks the finished picture is a real JPEG or PNG under the
1 MiB cap, copies it unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`), and verifies the copy byte-for-byte with a SHA-256
check. Same input, same bytes out, every run.

## How to run it

Python 3 with Pillow installed, and the DejaVu fonts (standard on most
Linux systems, at `/usr/share/fonts/truetype/dejavu`):

```sh
pip install pillow
python3 draw.py          # writes entry/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # validates and delivers it to out/entry.png
```

## What it achieved

Entered in the make.fun news-image bounty for 24 November 2026 (a $100
prize pool, 50 places paid). Round 3 scored **407,873 (11,384th of
14,561)** — an honest result: a real, working generator that did not reach
a paid place. The entry is kept here for the generator itself, which is
the part worth showing: a deterministic page layout in about 150 lines of
readable Python.

## License

MIT. See `LICENSE`.
