[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Mihnduck/makefun-kitten-picture-01/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/Mihnduck/makefun-kitten-picture-01/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

[Cutest Kitten Picture Showdown on make.fun](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

# Cutest Kitten Picture Showdown — make.fun entry

Entry for the Make.fun bounty
`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`
(Cutest Kitten Picture Showdown, $2, winner-take-all).

## The entry

`main.py` writes our original AI-generated kitten picture to
`/output/entry.png`: a tiny orange tabby kitten with huge round amber eyes
and a ladybug perched on its pink nose, in soft warm golden morning light on
a cream knitted blanket. The picture was generated in the building session
with an image-generation model — it is original work, not a photo copied from
the web or from another entry, and it contains no text.

## Files

- `main.py` — entrypoint: copies `kitten.jpg` to `/output/entry.png`
  (deterministic, no network, standard library only).
- `kitten.jpg` — the entry picture, 1024×1024 JPEG, 175,308 bytes
  (gate: whole PNG or JPEG, at most 1 MiB and 1024×1024 pixels).
- `LICENSE` — MIT.

## Run

```sh
python3 main.py
# writes /output/entry.png (or $OUTPUT_DIR/entry.png when OUTPUT_DIR is set)
```

## License

MIT — see `LICENSE`.
