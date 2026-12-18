#!/usr/bin/env python3
"""Count the French in Coquille journal entries.

Reads a Coquille backup (the CoquilleJournal-YYYY-MM-DD.zip file that Back Up Journal
saves) or single entry text files, and prints one row per entry: date, title, painting,
French words, sentences. Only the French counts: // notes, //: markers and /* */ blocks
are left out, the same way Coquille's checker skips them.

Usage:
  journal_stats.py CoquilleJournal-2026-12-16.zip [--since 2026-12-01] [--known vocabulary.md]
  journal_stats.py --text entry.txt [more.txt ...]
  add --json for machine-readable output.

With --known, it also lists words used in the entries that don't appear in that file,
which is a quick way to spot new vocabulary. It reads only the files you give it and
sends nothing anywhere.
"""

import argparse
import json
import re
import sys
import unicodedata
import zipfile
from datetime import datetime
from pathlib import Path

WORD = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:['’\-][0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*")
TITLE_DATE = re.compile(r"^(\d{4}-\d{2}-\d{2})\s*(.*)$")
SENTENCE_END = re.compile(r"[.!?…]+")
NEWLINES = "\n\r\x0b\x0c\x85\u2028\u2029"


def note_ranges(text):
    """Every note in text as (start, end) offsets, read left to right like Coquille's Notes.

    // runs to the end of its line and /* runs to the next */, or to the end of the text
    when nothing closes it. Inside a note the other syntax means nothing: a /* after //
    starts nothing, and neither does a // inside /* */. Notes don't nest.
    """
    ranges = []
    i = 0
    while i + 1 < len(text):
        if text[i] != "/":
            i += 1
            continue
        if text[i + 1] == "/":
            end = next((j for j in range(i, len(text)) if text[j] in NEWLINES), len(text))
        elif text[i + 1] == "*":
            close = text.find("*/", i + 2)
            end = len(text) if close < 0 else close + 2
        else:
            i += 1
            continue
        ranges.append((i, end))
        i = end
    return ranges


def french_text(text, ranges):
    """The entry with every note blanked out, as Coquille's checker sees it."""
    chars = list(text)
    for start, end in ranges:
        for j in range(start, end):
            if chars[j] not in NEWLINES:
                chars[j] = " "
    return "".join(chars)


def painting(text, ranges):
    """The first painting line's title: a //: tableau marker with only spaces before it."""
    for start, end in ranges:
        if not text.startswith("//:", start):
            continue
        line_start = max(text.rfind(c, 0, start) for c in NEWLINES) + 1
        if text[line_start:start].strip():
            continue
        body = text[start + 3:end].lstrip()
        keyword = body.split(maxsplit=1)[0] if body.split() else ""
        if keyword.lower() == "tableau":
            return body[len(keyword):].strip()
    return ""


def stats(name, text, date=None):
    text = unicodedata.normalize("NFC", text)
    ranges = note_ranges(text)
    french = french_text(text, ranges)
    words = WORD.findall(french)
    sentences = len(SENTENCE_END.findall(french))
    if words and not re.search(r"[.!?…]\s*$", french.strip()):
        sentences += 1  # a last sentence with no full stop
    title = name[:-4] if name.lower().endswith(".txt") else name
    dated = TITLE_DATE.match(title)
    if dated:
        # Coquille names entries "YYYY-MM-DD Title"; the name's date is the day it was
        # written, while file dates can be later (a restore or a sync resets them).
        date = datetime.strptime(dated.group(1), "%Y-%m-%d").astimezone()
        title = dated.group(2) or title
    return {
        "date": date,
        "title": title,
        "painting": painting(text, ranges),
        "words": len(words),
        "sentences": sentences,
        "vocabulary": sorted({w.lower().replace("’", "'") for w in words}),
    }


def parse_date(text):
    if not text:
        return None
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone()
    except ValueError:
        return None


def read_backup(path):
    with zipfile.ZipFile(path) as archive:
        try:
            manifest = json.loads(archive.read("manifest.json"))
        except KeyError:
            sys.exit(f"{path} isn't a Coquille journal backup: it has no manifest.json.")
        if manifest.get("formatVersion", 1) > 1:
            print("Note: this backup is from a newer Coquille; counts may be incomplete.", file=sys.stderr)
        rows = []
        for item in manifest.get("items", []):
            try:
                raw = archive.read("entries/" + item["path"])
            except KeyError:
                continue
            date = parse_date(item.get("created")) or parse_date(item.get("modified"))
            rows.append(stats(item["name"], raw.decode("utf-8", "replace"), date))
        return rows


def read_texts(paths):
    rows = []
    for p in paths:
        path = Path(p)
        date = datetime.fromtimestamp(path.stat().st_mtime).astimezone()
        rows.append(stats(path.name, path.read_text(encoding="utf-8", errors="replace"), date))
    return rows


def known_words(path):
    text = unicodedata.normalize("NFC", Path(path).read_text(encoding="utf-8")).lower()
    return {w.replace("’", "'") for w in WORD.findall(text)}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("backup", nargs="?", help="a CoquilleJournal-*.zip backup")
    parser.add_argument("--text", nargs="+", metavar="FILE", help="entry text files instead of a backup")
    parser.add_argument("--since", help="only entries on or after this date, YYYY-MM-DD")
    parser.add_argument("--known", help="a vocabulary file; list words not in it")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()

    if args.text:
        rows = read_texts(args.text)
    elif args.backup:
        rows = read_backup(args.backup)
    else:
        parser.error("give a backup .zip or --text files")

    if args.since:
        since = datetime.strptime(args.since, "%Y-%m-%d").date()
        rows = [r for r in rows if r["date"] and r["date"].date() >= since]
    rows.sort(key=lambda r: r["date"] or datetime.min.astimezone(), reverse=True)

    new_words = []
    if args.known:
        known = known_words(args.known)
        used = {w for r in rows for w in r["vocabulary"]}
        new_words = sorted(w for w in used if w not in known and not w.isdigit())

    if args.json:
        out = [{**r, "date": r["date"].isoformat() if r["date"] else None} for r in rows]
        print(json.dumps({"entries": out, "newWords": new_words}, ensure_ascii=False, indent=2))
        return

    print("| Date | Title | Painting | Words | Sentences |")
    print("| --- | --- | --- | --- | --- |")
    for r in rows:
        day = r["date"].strftime("%Y-%m-%d") if r["date"] else ""
        print(f"| {day} | {r['title']} | {r['painting']} | {r['words']} | {r['sentences']} |")
    total = sum(r["words"] for r in rows)
    print(f"\n{len(rows)} entries, {total} French words.")
    if args.known:
        print(f"\nNot in {Path(args.known).name} ({len(new_words)}): " + ", ".join(new_words))


if __name__ == "__main__":
    main()
