Nearly nine in ten of the 202 writing systems with an ISO 15924 code are now in Unicode, the standard that lets computers store and display text. Only 24 of them were in Unicode 1.1 in 1993; the rest arrived over the following three decades, 23 in one release, Unicode 7.0, in 2014. About 25 coded scripts are still not encoded, among them Mayan hieroglyphs, the Indus script and Rongorongo, as well as invented ones such as Tolkien's Tengwar and Klingon. This dataset lists every ISO 15924 code, the four-letter tags such as Latn, Cyrl and Arab used in language tags and fonts, with the Unicode version that first encoded each script.

## What stands out

- **Unicode keeps adding scripts**: seven in version 16.0 (2024), including Garay and Tulu-Tigalari, four in 17.0 (2025), including Sidetic, and three in 18.0 (2026): Jurchen, Proto-Cuneiform and Small Seal.
- **Some codes are not scripts at all**: Zmth is mathematical notation, Zsye emoji, Zxxx unwritten documents, and Jpan stands for the mix of Han, Hiragana and Katakana used in Japanese.

## Data

- `data/scripts.csv`: one row per ISO 15924 code: the four-letter code and three-digit number, English and French names, what kind of code it is (script, variant, alias for a combination, or special), the alias used in Unicode's character database, the Unicode version that first encoded the script, and the date of the entry's latest change.

The `kind` column is derived here from the code and name: codes starting with Q, and Z codes other than Zanb (Zanabazar Square, a real script), are special, names saying "alias for" are aliases and names saying "variant" are variants. Counts of scripts above use only rows of kind "script". Unicode 1.1, the first version after Unicode merged with ISO 10646, is where the registry starts its versions.

The registry can lag behind Unicode: in December 2026 it still gave no version for the seven scripts added in Unicode 17.0 and 18.0. Where it gives none for a script, the alias and version here come from the [Unicode Character Database](https://www.unicode.org/Public/UCD/latest/ucd/).

## Source and licence

Unicode, Inc., as [ISO 15924 Registration Authority](https://www.unicode.org/iso15924/), from its [code list](https://www.unicode.org/iso15924/iso15924.txt), with the newest Unicode versions filled in from the [Unicode Character Database](https://www.unicode.org/Public/UCD/latest/ucd/). Unicode's terms put its data files under the permissive [Unicode License v3](https://www.unicode.org/license.txt); the ISO 15924 list sits outside the folders those terms name, but it is a list of codes and names, which are facts, so this package uses the same licence by analogy. Please credit the ISO 15924 Registration Authority.

## Upkeep

Updated monthly. A GitHub Actions job reads the registry and the Unicode Character Database each month, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. New codes usually arrive with new Unicode versions.
