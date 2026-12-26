"""Build the ISO 15924 list of codes for writing systems (scripts) from the registration authority's file,
https://www.unicode.org/iso15924/iso15924.txt (semicolon-separated, # comments).
The registry can lag Unicode by more than a release (in December 2026 it had no version for scripts added in Unicode
17.0 and 18.0), so where it gives no version, the alias and first version come from the Unicode Character Database.
Writes data/scripts.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.unicode.org/iso15924/iso15924.txt"
UCD = "https://www.unicode.org/Public/UCD/latest/ucd/"


def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read().decode("utf-8-sig")


def ucd(name):
    """The semicolon-separated fields of each data line of a Unicode Character Database file."""
    lines = (line.split("#")[0].strip() for line in fetch(UCD + name).splitlines())
    return [[x.strip() for x in line.split(";")] for line in lines if line]


def chars(span):
    a, _, b = span.partition("..")
    return range(int(a, 16), int(b or a, 16) + 1)


def encoded_scripts():
    """{ISO 15924 code: (script alias, first Unicode version with a character of that script)}"""
    age = {c: v for span, v in ucd("DerivedAge.txt") for c in chars(span)}
    first = {}
    for span, script in ucd("Scripts.txt"):
        for c in chars(span):
            first[script] = min(first.get(script, age[c]), age[c], key=lambda v: [int(x) for x in v.split(".")])
    out = {r[1]: (r[2], first[r[2]]) for r in ucd("PropertyValueAliases.txt") if r[0] == "sc" and r[2] in first}
    assert len(out) > 170, len(out)
    return out


def main():
    text = fetch(URL)
    encoded = encoded_scripts()
    assert "Code;N°;English Name;Nom français;PVA;Unicode Version;Date" in text, "header changed"
    rows = []
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        code, num, en, fr, pva, ver, date = [x.strip() for x in line.split(";")]
        assert re.fullmatch(r"[A-Z][a-z]{3}", code) and re.fullmatch(r"\d{3}", num), line
        assert re.fullmatch(r"(\d+\.\d+)?", ver) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", date), line
        kind = ("special" if code[0] == "Q" or (code[0] == "Z" and pva in ("", "Inherited", "Common", "Unknown")) else "alias" if "alias for" in en.lower()
                else "variant" if "variant" in en.lower() else "script")
        if kind == "script" and not ver and code in encoded:
            pva, ver = encoded[code]
        rows.append([code, num, en, fr, kind, pva, ver, date])
    assert len(rows) > 200 and len({r[0] for r in rows}) == len(rows), len(rows)
    with open(ROOT / "data" / "scripts.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "number", "english_name", "french_name", "kind", "unicode_alias", "unicode_version", "date"])
        w.writerows(rows)
    print(f"{len(rows)} codes, {sum(1 for r in rows if r[6])} in Unicode")


if __name__ == "__main__":
    main()
