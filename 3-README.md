# arabic-text-normalize

A small script I use to tidy Arabic text before pasting it into reports,
spreadsheets or chat. It removes diacritics and tatweel, unifies the different
alef and ya forms, and collapses stray whitespace, so the same word does not
end up stored three different ways.

Standard library only, no dependencies.

## Usage

```bash
python3 normalize.py notes.txt > clean.txt
echo "العَرَبِيَّة" | python3 normalize.py
```

Pass `--ta-marbuta` if you also want ة turned into ه. That is handy when
matching names that are written both ways, but it is not right for every word,
so it is off by default.

## Tests

```bash
python3 -m unittest
```
