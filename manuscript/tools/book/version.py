"""The book's version, its base Doc and its file names, in one place.

    python3 manuscript/tools/book/version.py              what the book is right now
    python3 manuscript/tools/book/version.py bump v11     set the next version (writes book.json), on CT's word only
    python3 manuscript/tools/book/version.py pdf-title "the Chapter 17 second Sunday" [--date "29 Nov"]

CT, 29 Nov 2026: "remove ambiguous naming, and use variables / constants to help keep track of version bumps and
edit correctly across versions." Before that day the build was make_v6.py and wrote v6.txt, whatever version it built,
because the script was written for v6 on 25 November. Every tool now takes its names from here:

- VERSION is the one version label, the same one the PDF build prints. It lives in publication/novel/build/book.json
  ("version"), because the publication build already read it from there. A version bump changes that one field.
- The edit numbers are counted, never typed: the last edit is the highest number in ops.py, the next edit is one more,
  and the check rows are counted from checks.py.
- BASE_DOC is the Google Doc every build starts from. It is the v5 Doc ("StS v5 draft (Nov 23)"), and it stays the
  base whatever the version: the book is that Doc plus every logged edit. "v5" in its title is its own name, not the
  book's version.
- The build writes BOOK_TEXT, BOOK_DOCX and BOOK_READ, and a BUILD_STAMP that says which version and edits they hold.
"""
import json, re, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
NOVEL = REPO / "manuscript" / "novel"
BOOK_JSON = REPO / "publication" / "novel" / "build" / "book.json"

BASE_DOC_ID = "1TyvxCS0y_FPXGllFo3vaO2AqyoCBrS-VWX9Aslmp0hA"
BASE_DOC_TITLE = "StS v5 draft (Nov 23)"
BASE_EDITS = (1, 86)          # CT's edits 1 to 86 are suggestions inside the base Doc; ops.py holds 87 onward

BOOK_TEXT = "book.txt"        # the built text, one paragraph a line (was v6.txt)
BOOK_DOCX = "book.docx"       # the built Word file, for the PDF build and Drive (was v6.docx)
BOOK_READ = "book-read.json"  # a Docs-like read of the build, for verify.py (was v6-read.json)
BUILD_STAMP = "build.json"    # what the build holds: version, edits, check rows, base Doc revision, hashes

DRIVE_FOLDER = "1QmqU-MsDcqfh1sC5Q_DsGeqcdyf_kLB_"   # "StS Publication Files"
DRIVE_OLDER = "12CbC-hEUy_5rArVtz8v393rc_ciV9Ltv"    # "Older builds"


def version():
    """The version label, as book.json has it ("v10")."""
    return json.loads(BOOK_JSON.read_text())["version"]


def label():
    """The version as CT writes it ("V10")."""
    return version().upper()


def last_edit():
    """The highest edit number in ops.py."""
    sys.path.insert(0, str(HERE))
    from ops import OPS
    return max(e for e, *_ in OPS)


def next_edit():
    return last_edit() + 1


def check_rows():
    sys.path.insert(0, str(HERE))
    from checks import C
    return len(C)


def pdf_title(note="", day=None, kind="large print"):
    """The Drive title for a new CURRENT PDF, by the naming rule in EDIT-LOGGING-PROCEDURE.md."""
    day = day or date.today().strftime("%-d %b")
    extra = f", {note}" if note else ""
    return f"StS {version()} {kind} CURRENT ({day}, edits 1 to {last_edit()}{extra}).pdf"


def old_pdf_title(edits_to, newer_id, kind="large print", day=None, ver=None):
    """The title an older CURRENT PDF gets when a new one replaces it."""
    when = f"{day}, " if day else ""
    return f"OLD: StS {ver or version()} {kind} ({when}edits 1 to {edits_to}) (newer: {newer_id}).pdf"


def stamp(text, base_revision=""):
    """The build stamp for a built text."""
    import hashlib
    return {"version": version(), "label": label(), "edits": [1, last_edit()], "next_edit": next_edit(),
            "check_rows": check_rows(), "base_doc": {"id": BASE_DOC_ID, "title": BASE_DOC_TITLE,
                                                     "revision": base_revision},
            "words": len(text.split()), "sha256": hashlib.sha256(text.encode()).hexdigest(),
            "built": date.today().isoformat()}


def bump(new):
    """Set the version in book.json. A bump is CT's call; the build and the PDF titles follow it."""
    if not re.fullmatch(r"v\d+", new):
        sys.exit("a version is v and a number, like v11")
    d = json.loads(BOOK_JSON.read_text())
    old = d["version"]
    d["version"] = new
    BOOK_JSON.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    print(f"version {old} -> {new} in {BOOK_JSON.relative_to(REPO)}")


def main():
    a = sys.argv[1:]
    if a[:1] == ["bump"] and len(a) == 2:
        return bump(a[1])
    if a[:1] == ["pdf-title"]:
        day = a[a.index("--date") + 1] if "--date" in a else None
        note = a[1] if len(a) > 1 and a[1] != "--date" else ""
        return print(pdf_title(note, day))
    print(f"version      {version()} ({label()}), from {BOOK_JSON.relative_to(REPO)}")
    print(f"edits        1 to {last_edit()} (1 to {BASE_EDITS[1]} in the base Doc, {BASE_EDITS[1] + 1} onward in ops.py)")
    print(f"next edit    {next_edit()}")
    print(f"check rows   {check_rows()}")
    print(f"base Doc     {BASE_DOC_TITLE} ({BASE_DOC_ID})")
    print(f"build writes {BOOK_TEXT}, {BOOK_DOCX}, {BOOK_READ}, {BUILD_STAMP}")
    print(f"next PDF     {pdf_title()}")


if __name__ == "__main__":
    main()
