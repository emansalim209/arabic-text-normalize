# arabic-text-normalize

A small Arabic text-normalization utility (demo). It removes diacritics and
tatweel, unifies the different alef and ya forms, and collapses stray
whitespace.

Standard library only, no dependencies.

## Usage

```bash
python3 normalize.py notes.txt > clean.txt
echo "العَرَبِيَّة" | python3 normalize.py
```

Pass `--ta-marbuta` to also turn ة into ه. This is off by default because it is
not correct for every word.

## Tests

```bash
python3 -m unittest
```
