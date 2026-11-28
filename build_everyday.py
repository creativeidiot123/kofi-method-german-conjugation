"""Build the conversational edition. pip install genanki"""
import argparse
import csv
import html
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent
MODEL_ID = 1827319042
DECK_IDS = {"01_Core": 1827319043, "02_Everyday": 1827319044, "03_Extra": 1827319045}
CLOZE = re.compile(r"\{\{c1::(.*?)::(.*?)\}\}")

def load_rows():
    with (ROOT / "everyday_cards.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    seen = set()
    for row in rows:
        if row["id"] in seen or row["priority"] not in DECK_IDS:
            raise ValueError("Invalid row: " + row["id"])
        seen.add(row["id"])
        if not CLOZE.search(row["prompt"]) or CLOZE.sub(lambda m: m.group(1), row["prompt"]) != row["answer"]:
            raise ValueError("Cloze mismatch: " + row["id"])
    return rows

def build(rows, include_extra=False, tts=True):
    import genanki
    audio = '<div>{{tts de_DE:Answer}}</div>' if tts else ''
    model = genanki.Model(
        MODEL_ID, "KOFI Everyday German",
        fields=[{"name": n} for n in ("Prompt", "Answer", "Notes", "Form", "ID")],
        templates=[{"name": "Cloze", "qfmt": '<div class="form">{{Form}}</div>{{cloze:Prompt}}',
                    "afmt": '<div class="form">{{Form}}</div>{{cloze:Prompt}}' + audio + '<hr><div class="notes">{{Notes}}</div>'}],
        css=".card {font-family:Arial;font-size:25px;text-align:center;line-height:1.5;} .form,.notes {font-size:15px;opacity:.75;} .cloze {font-weight:bold;color:#d18e20;}",
        model_type=genanki.Model.CLOZE)
    decks = {k: genanki.Deck(v, "KOFI Everyday German::" + k.replace("_"," ")) for k,v in DECK_IDS.items() if include_extra or k != "03_Extra"}
    for row in rows:
        if row["priority"] not in decks:
            continue
        tags = ["priority::"+row["priority"], "verb::"+row["verb"].replace(" ","_"), "form::"+row["form"]]
        fields = [html.escape(row[k], quote=False) for k in ("prompt","answer","notes","form","id")]
        note = genanki.Note(model=model, fields=fields, tags=tags, guid=genanki.guid_for("kofi-everyday-v1",row["id"]))
        decks[row["priority"]].add_note(note)
    return list(decks.values())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-extra",action="store_true")
    ap.add_argument("--no-tts",action="store_true")
    ap.add_argument("--check",action="store_true",help="Validate without genanki")
    args = ap.parse_args()
    rows = load_rows()
    print("Cards by tier:",dict(Counter(r["priority"] for r in rows)))
    print("Cards by form:",dict(Counter(r["form"] for r in rows)))
    if args.check:
        return
    import genanki
    path = ROOT / ("kofi_everyday_full.apkg" if args.include_extra else "kofi_everyday.apkg")
    genanki.Package(build(rows,args.include_extra,not args.no_tts)).write_to_file(str(path))
    print(path)

if __name__ == "__main__":
    main()
