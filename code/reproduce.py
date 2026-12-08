"""Reproduce the cipher lines and the editorial word count."""
import csv
import json
import re
from collections import Counter
from itertools import groupby
from pathlib import Path

root = Path(__file__).resolve().parents[1]
key = json.loads((root / "key_final.json").read_text())["codes"]
counts = Counter()
stream = []
result = []


def decode(code):
    entry = key[code]
    if entry["status"] == "open":
        return f"[{code}]"
    if entry["status"] == "doubtful":
        return f"[?{entry['value']}]"
    return entry["value"]


for line in (root / "transcription.txt").read_text().splitlines():
    if not line or line.startswith("#"):
        continue
    label, body = line.split(" ", 1)
    tokens = re.findall(r"\{[^}]*\}|\d+", body)
    if " ".join(tokens) != " ".join(body.split()):
        raise ValueError(f"Unrecognized transcription on {label}")
    parts = []
    for clear, run in groupby(tokens, lambda token: token.startswith("{")):
        if clear:
            parts.extend(run)
        else:
            codes = list(run)
            counts.update(codes)
            letters = "".join(map(decode, codes))
            parts.append(letters)
            stream.append(letters)
    result.extend([f"{label}  CIPHER: " + " ".join(tokens),
                   f"{label}  DECODE: " + " ".join(parts)])

expected = [s for s in (root / "decryption.txt").read_text().splitlines() if s.startswith("L")]
if result != expected or counts != {c: e["n"] for c, e in key.items()}:
    raise ValueError("Decryption or symbol frequencies differ")
with (root / "words.tsv").open() as table:
    words = list(csv.DictReader(table, delimiter="\t"))
if "".join(w["raw"] for w in words) != "".join(stream):
    raise ValueError("Word divisions differ from key output")
read = sum(w["status"] == "read" for w in words)
groups = sum(counts.values())
if (groups, len(words), read) != (418, 73, 62):
    raise ValueError("Edition totals differ")
print(f"{groups} groups verified. {read}/{len(words)} cipher words read ({100*read/len(words):.1f}%).")
