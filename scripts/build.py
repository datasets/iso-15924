"""Build the ISO 15924 list of codes for writing systems (scripts) from the registration authority's file,
https://www.unicode.org/iso15924/iso15924.txt (semicolon-separated, # comments).
Writes data/scripts.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.unicode.org/iso15924/iso15924.txt"


def main():
    text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=60).read().decode("utf-8-sig")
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
        rows.append([code, num, en, fr, kind, pva, ver, date])
    assert len(rows) > 200 and len({r[0] for r in rows}) == len(rows), len(rows)
    with open(ROOT / "data" / "scripts.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "number", "english_name", "french_name", "kind", "unicode_alias", "unicode_version", "date"])
        w.writerows(rows)
    print(f"{len(rows)} codes, {sum(1 for r in rows if r[6])} in Unicode")


if __name__ == "__main__":
    main()
