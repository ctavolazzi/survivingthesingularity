"""The sheets bridge: the Google Sheets the novel keeps in Drive, tied to the files here that make them.

    python3 manuscript/tools/edits-v6/sheets_bridge.py status [--strict]
    python3 manuscript/tools/edits-v6/sheets_bridge.py check OUT/v6.txt [--no-regen]
    python3 manuscript/tools/edits-v6/sheets_bridge.py links [--fix]
    python3 manuscript/tools/edits-v6/sheets_bridge.py pointers OUT/v6.txt [--fix]
    python3 manuscript/tools/edits-v6/sheets_bridge.py twins [--fix]
    python3 manuscript/tools/edits-v6/sheets_bridge.py stage KEY OUTDIR
    python3 manuscript/tools/edits-v6/sheets_bridge.py copies KEY STAGING.json
    python3 manuscript/tools/edits-v6/sheets_bridge.py plan KEY TARGET.json [--edit N]
    python3 manuscript/tools/edits-v6/sheets_bridge.py verify KEY READ.json [--edit N] [--json OUT] [--novel DIR]
    python3 manuscript/tools/edits-v6/sheets_bridge.py record KEY --edit N --verified OUT.json --read READ.json [--id NEWID]
    python3 manuscript/tools/edits-v6/sheets_bridge.py export md
    python3 manuscript/tools/edits-v6/sheets_bridge.py selftest

Written 29 Nov 2026, on CT's word: "Updating all the spreadsheets and creating some kind of code bridge to allow
for them to really make sure everything is carefully and thoroughly connected and up to date."

It is the sheets' counterpart of scripts/sts-bridge.mjs, and works the same way: it reads and writes files and
never calls Google. Claude does the Drive calls with the connectors, saves each result to a file, and this script
says what to send and whether what is in Drive now is what the repository says it should be.

The registry is manuscript/novel/sheets-bridge.json: each workbook (its Drive id), each tab (its gid and the file
that makes it), and the edit each workbook holds. Nothing else in the repository says which Drive tab is which
file, so a new sheet is added there first.

What each command tests, with no Google call:
  status    each workbook against the newest edit in ops.py AND against the source files it was verified from:
            current, behind by N edits, or "changed since the last sync"; and the order to bring them up in
  check     the registry is whole (every file exists, every spreadsheet file under manuscript/novel is accounted
            for); every HYPERLINK in the map and the problems sheet opens the row it names; every `line N` that
            sits beside a quoted line holds that line in the built book; every CSV agrees with its xlsx twin;
            the problems sheet's "N of the M scenes" is true; sheets_agree.py and the scene sheet check pass;
            the hand-kept "Numbers to check" tab names real scenes that hold its quotes (both ways); every Drive
            workbook holds the newest edit and the files it was verified from; the notes (procedure, TODO, STATE,
            LOG) all say the same edit; and every generator, run again into a copy, writes the file in the repo
            byte for byte (--no-regen skips that, about 5 seconds). Run it on a v6.txt built at the newest edit
  links     the HYPERLINK check alone; --fix rewrites a wrong row in the xlsx in place, changing nothing else
  pointers  the `line N` check alone; --fix moves each pointer that has a quote beside it to the line that
            holds the quote (xlsx tabs; nothing else in the file changes)
  twins     CSV against xlsx; --fix rewrites the xlsx values of a twin marked syncXlsx from its CSV
  stage     builds the file to upload to Drive for one workbook and prints the upload call
  copies    prints the copy_sheet_to_another_spreadsheet calls (needs a read of the staging sheet's tab ids)
  plan      prints the one update_spreadsheet call that clears each tab, pastes its copy over it and deletes the copy
  verify    compares a saved read of the workbook in Drive with the files, cell by cell, and checks the title, the
            tab ids and the links. Exit 1 on any difference
  record    after verify passes: writes the edit and any new id into the registry
  export    SHEETS-BRIDGE.md: the registry as a page

The way a workbook is brought up to date (the recipe `stage` prints for each):
  1. stage            writes the upload file under OUTDIR
  2. Drive create_file with the file reference it prints (converts to a Sheet); then get_spreadsheet on the new
     Sheet with fields ["properties.title","sheets.properties"], saved to STAGING.json
  3. copies           for each tab, Sheets copy_sheet_to_another_spreadsheet into the workbook; then get_spreadsheet
     on the workbook, same fields, saved to TARGET.json
  4. plan             the update_spreadsheet call; send it
  5. get_spreadsheet on the workbook with includeGridData and the readFields `stage` printed (title, tab
     properties, userEnteredValue; a small workbook adds effectiveFormat so the result is saved), saved to READ.json. The connector saves a big result to a file and
     prints only its path; copy that file to READ.json
  6. verify, then record (record is given the same READ.json and refuses another one; it stores the hash of every
     source file that was compared, so `status` can say a source changed after the sync)
  7. Retitle the staging Sheet "OLD: staging copy (...)" and move it to Older builds. Never trash.
Order: a workbook that links into another (the map and the problems sheet open rows of the scene sheet and the
story checks: registry `dependsOn`) is brought up after them, and `record` refuses otherwise.
A workbook whose mode is "remake" (the map: a chart and formulas that point at other tabs cannot be copied tab by
tab) is uploaded whole as a new Sheet; its old copy is retitled "OLD: ... (newer: ID)" and moved to Older builds,
and `record` takes the new id and tab ids from READ.json.
"""
import argparse
import csv
import hashlib
import html
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
NOVEL = REPO / "manuscript" / "novel"
REG_PATH = NOVEL / "sheets-bridge.json"
sys.path.insert(0, str(HERE))

NUM = re.compile(r"^-?(0|[1-9]\d*)(\.\d+)?$")
PCT = re.compile(r"^-?(0|[1-9]\d*)(\.\d+)?%$")
LINK = re.compile(r'=HYPERLINK\(\s*"(https://docs\.google\.com/spreadsheets/d/([^/"]+)/edit#gid=(\d+)&range=A(\d+))"\s*,\s*"([^"]*)"\s*\)')
# What Claude asks get_spreadsheet for. A small workbook's read comes back inside the chat (about 15,000 tokens)
# unless it is big enough to be saved to a file, so a workbook marked "padRead" adds effectiveFormat, which is only
# there to make the result big; verify ignores it. Never pad a big workbook: the 16-tab story checks read with
# padding was too big for the connector and it dropped the connection.
READ_FIELDS = ["properties.title", "sheets.properties", "sheets.data.rowData.values.userEnteredValue"]
PAD_FIELD = "sheets.data.rowData.values.effectiveFormat"
PROP_FIELDS = ["properties.title", "sheets.properties"]


# ---------------------------------------------------------------- registry

def load_reg(path=REG_PATH):
    return json.load(open(path, encoding="utf-8"))


def save_reg(reg, path=REG_PATH):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(reg, f, indent=2, ensure_ascii=False)
        f.write("\n")


def wb_of(reg, key):
    for w in reg["workbooks"]:
        if w["key"] == key:
            return w
    sys.exit("No workbook called %r. Keys: %s" % (key, ", ".join(w["key"] for w in reg["workbooks"])))


def current_edit():
    from ops import OPS
    return max(n for n, *_ in OPS)


def title_for(w, edit):
    return w["titleTemplate"].format(base=w["title"], edit=edit)


# ---------------------------------------------------------------- cells

def canon(v):
    """One spelling for a cell, so 6, 6.0 and "6" agree."""
    if v is None:
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, (int, float)):
        if isinstance(v, float) and v.is_integer():
            v = int(v)
        return str(v)
    s = str(v).replace("\r\n", "\n")
    if PCT.match(s):                       # "6.4%" typed as text and 0.064 shown as 6.4% are the same cell
        return format((Decimal(s[:-1]) / 100).normalize(), "f")
    if NUM.match(s):
        f = float(s)
        return str(int(f)) if f.is_integer() else repr(f)
    return s


def fnorm(f):
    """A formula without the spaces between its tokens. Text inside "quotes" is kept exactly."""
    parts = re.split(r'("(?:[^"]|"")*")', f)
    return "".join(p if i % 2 else re.sub(r"\s+", "", p) for i, p in enumerate(parts))


def trim(rows):
    """Drop empty rows at the bottom and empty columns at the right."""
    rows = [list(r) for r in rows]
    while rows and all(c in (None, "") for c in rows[-1]):
        rows.pop()
    width = 0
    for r in rows:
        for i, c in enumerate(r):
            if c not in (None, ""):
                width = max(width, i + 1)
    return [(r + [None] * width)[:width] for r in rows]


def read_csv_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return trim(list(csv.reader(f)))


def read_xlsx_sheet(path, sheet):
    import openpyxl
    wb = openpyxl.load_workbook(path)
    return trim([list(r) for r in wb[sheet].iter_rows(values_only=True)])


def expected(w, tab, novel=NOVEL):
    """The tab's cells as the repository says they should be: rows of values; a formula is a string starting '='."""
    if w["format"] == "csv":
        return read_csv_rows(Path(novel) / tab["source"])
    return read_xlsx_sheet(Path(novel) / w["xlsx"], tab["sheet"])


def source_files(w):
    if w["format"] == "xlsx":
        return [w["xlsx"]]
    return [t["source"] for t in w["tabs"] if t.get("source")]


# ---------------------------------------------------------------- reading what Drive sent back

def parse_read(path):
    """A saved get_spreadsheet result -> (title, {tab title: {gid, rows, cols, cells{(r,c): ('f'|'v', text)}}})."""
    d = json.load(open(path, encoding="utf-8"))
    d = d.get("content", d)
    title = d.get("properties", {}).get("title")
    tabs = {}
    for s in d.get("sheets", []):
        p = s["properties"]
        cells = {}
        for data in s.get("data", []):
            r0, c0 = data.get("startRow", 0), data.get("startColumn", 0)
            for ri, row in enumerate(data.get("rowData", [])):
                for ci, cell in enumerate(row.get("values", [])):
                    u = cell.get("userEnteredValue")
                    if not u:
                        continue
                    if "formulaValue" in u:
                        cells[(r0 + ri, c0 + ci)] = ("f", u["formulaValue"])
                    elif "stringValue" in u:
                        if u["stringValue"] != "":
                            cells[(r0 + ri, c0 + ci)] = ("v", canon(u["stringValue"]))
                    elif "numberValue" in u:
                        cells[(r0 + ri, c0 + ci)] = ("v", canon(u["numberValue"]))
                    elif "boolValue" in u:
                        cells[(r0 + ri, c0 + ci)] = ("v", canon(u["boolValue"]))
        g = p.get("gridProperties", {})
        tabs[p["title"]] = {"gid": p["sheetId"], "rows": g.get("rowCount", 0), "cols": g.get("columnCount", 0),
                            "cells": cells, "has_data": bool(s.get("data"))}
    return title, tabs


def a1(r, c):
    s = ""
    c += 1
    while c:
        c, m = divmod(c - 1, 26)
        s = chr(65 + m) + s
    return "%s%d" % (s, r + 1)


# ---------------------------------------------------------------- links

def link_targets(reg, novel=NOVEL):
    """(workbook id, gid) -> list of first-column labels by row, from the files that make that tab."""
    out = {}
    for w in reg["workbooks"]:
        for t in w["tabs"]:
            if w["format"] == "csv" and t.get("source") and (Path(novel) / t["source"]).exists():
                out[(w["id"], str(t["gid"]))] = [str(canon(r[0])) if r else "" for r in read_csv_rows(Path(novel) / t["source"])]
    return out


def label_id(label):
    m = re.search(r"#?(\d+)$", label)
    return m.group(1) if m else label


def check_link(m, targets):
    """Return None if the link opens the row its label names, else a sentence."""
    url, wid, gid, row, label = m.groups()
    labels = targets.get((wid, gid))
    if labels is None:
        return "points at a tab the registry does not know (%s, gid %s)" % (wid, gid)
    row = int(row)
    want = label_id(label)
    got = labels[row - 1] if 0 < row <= len(labels) else None
    if got != want:
        where = [i + 1 for i, v in enumerate(labels) if v == want]
        return "opens row %d, which holds #%s; #%s is on row %s" % (row, got, want, ", ".join(map(str, where)) or "nowhere")
    return None


def formulas_in(rows):
    for ri, r in enumerate(rows):
        for ci, v in enumerate(r):
            if isinstance(v, str) and v.startswith("=HYPERLINK"):
                yield ri, ci, v


def scan_links(reg, novel=NOVEL):
    """Check every HYPERLINK in the xlsx workbooks. Returns (count, [(file, tab, cell, problem, fixed formula)])."""
    targets = link_targets(reg, novel)
    n, bad = 0, []
    for w in reg["workbooks"]:
        if w["format"] != "xlsx":
            continue
        for t in w["tabs"]:
            rows = expected(w, t, novel)
            for ri, ci, f in formulas_in(rows):
                n += 1
                m = LINK.match(f)
                if not m:
                    bad.append((w["xlsx"], t["name"], a1(ri, ci), "a HYPERLINK in a shape the bridge does not read", None))
                    continue
                p = check_link(m, targets)
                if p:
                    url, wid, gid, row, label = m.groups()
                    labels = targets.get((wid, gid))
                    fixed = None
                    if labels:
                        want = label_id(label)
                        if want in labels:
                            fixed = f.replace("range=A%s" % row, "range=A%d" % (labels.index(want) + 1))
                    bad.append((w["xlsx"], t["name"], a1(ri, ci), p, fixed))
    return n, bad


def patch_xlsx(path, edit_sheet_xml):
    """Rewrite an xlsx by passing each worksheet's XML text through edit_sheet_xml(name, text). Nothing else in the file changes."""
    tmp = Path(str(path) + ".tmp")
    zin = zipfile.ZipFile(path)
    try:
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if re.match(r"xl/worksheets/sheet\d+\.xml$", item.filename):
                    data = edit_sheet_xml(item.filename, data.decode("utf-8")).encode("utf-8")
                zout.writestr(item, data)
        zin.close()
        tmp.replace(path)
    finally:
        zin.close()
        if tmp.exists():
            tmp.unlink()


def fix_links_in_xlsx(path, targets):
    """Rewrite wrong HYPERLINK rows inside the xlsx's sheet XML. A link it cannot place is left as it is."""
    changed = 0

    def one(mo):
        nonlocal changed
        f = html.unescape(mo.group(2))
        m = LINK.match("=" + f.lstrip("="))
        if not m or (m.group(2), m.group(3)) not in targets or not check_link(m, targets):
            return mo.group(0)
        url, wid, gid, row, label = m.groups()
        labels = targets[(wid, gid)]
        want = label_id(label)
        if want not in labels:
            return mo.group(0)
        new = f.replace("range=A%s" % row, "range=A%d" % (labels.index(want) + 1))
        changed += 1
        return mo.group(1) + html.escape(new, quote=False) + mo.group(3)

    # a formula holds no "<", so the pattern cannot run past its own </f>
    patch_xlsx(path, lambda name, text: re.sub(r"(<f[^>]*>)([^<]*HYPERLINK[^<]*)(</f>)", one, text))
    return changed


# ---------------------------------------------------------------- commands

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def drifted(w, novel=NOVEL):
    """Source files that are not the ones recorded at the last verified sync; None if nothing was recorded."""
    rec = w.get("sources")
    if rec is None:
        return None
    gone = [f for f, h in rec.items() if not (Path(novel) / f).exists() or sha(Path(novel) / f) != h]
    return gone + [f for f in source_files(w) if f not in rec]


def state_of(w, cur):
    if cur - w["heldAt"] > 0:
        return "behind by %d" % (cur - w["heldAt"])
    d = drifted(w)
    if d is None:
        return "no source hashes yet (verify, then record)"
    if d:
        return "behind: %s changed since the last sync" % ", ".join(d)
    return "current"


def cmd_status(a, reg):
    cur = current_edit()
    print("The newest edit in ops.py is %d.\n" % cur)
    behind = 0
    for w in reg["workbooks"]:
        st = state_of(w, cur)
        behind += st != "current"
        print("  %-13s holds edit %-4d %2d tabs  %s  [%s]" % (w["key"], w["heldAt"], len(w["tabs"]), w["id"], st))
    order = [w["key"] for w in reg["workbooks"] if not w.get("dependsOn")] + [w["key"] for w in reg["workbooks"] if w.get("dependsOn")]
    print("\n%d of %d workbooks are behind. Bring them up in this order (a sheet that links into another goes after it): %s." % (behind, len(reg["workbooks"]), ", ".join(order)))
    return 1 if (behind and a.strict) else 0


def cmd_links(a, reg):
    n, bad = scan_links(reg)
    for f, tab, cell, p, fixed in bad:
        print("%s, %s %s: %s%s" % (f, tab, cell, p, "" if fixed else " (no fix known)"))
    print("%d links read, %d wrong." % (n, len(bad)))
    if a.fix and bad:
        targets = link_targets(reg)
        for w in reg["workbooks"]:
            if w["format"] == "xlsx" and any(b[0] == w["xlsx"] for b in bad):
                c = fix_links_in_xlsx(NOVEL / w["xlsx"], targets)
                print("fixed %d links in %s" % (c, w["xlsx"]))
        n2, bad2 = scan_links(reg)
        print("after the fix: %d links read, %d wrong." % (n2, len(bad2)))
        return 1 if bad2 else 0
    return 1 if bad else 0


def spreadsheet_files():
    return sorted(p.relative_to(NOVEL).as_posix() for p in NOVEL.rglob("*") if p.suffix in (".csv", ".xlsx"))


def accounted_files(reg):
    out = set()
    for w in reg["workbooks"]:
        out.update(source_files(w))
    out.update(r["file"] for r in reg["repoOnly"])
    return out


def run(cmd, cwd=REPO):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr)


def cmd_check(a, reg):
    book = Path(a.book).resolve()
    fails = []

    def ok(msg):
        print("  ok    " + msg)

    def fail(msg):
        fails.append(msg)
        print("  FAIL  " + msg)

    def note(msg):
        print("  note  " + msg)

    def report(msgs, good):
        if msgs:
            for m in msgs:
                fail(m)
        else:
            ok(good)

    print("Registry")
    for w in reg["workbooks"]:
        for f in source_files(w):
            if not (NOVEL / f).exists():
                fail("%s: %s is not in manuscript/novel" % (w["key"], f))
        gids = [t["gid"] for t in w["tabs"]]
        names = [t["name"] for t in w["tabs"]]
        if len(set(gids)) != len(gids) or len(set(names)) != len(names):
            fail("%s: a tab name or gid is used twice" % w["key"])
        if w["heldAt"] > current_edit():
            fail("%s holds edit %d, newer than ops.py's %d" % (w["key"], w["heldAt"], current_edit()))
    page = NOVEL / "SHEETS-BRIDGE.md"
    if not page.exists() or page.read_text(encoding="utf-8") != export_text(reg):
        fail("SHEETS-BRIDGE.md is not what `export md` writes from the registry (`python3 manuscript/tools/edits-v6/sheets_bridge.py export md > manuscript/novel/SHEETS-BRIDGE.md`)")
    else:
        ok("SHEETS-BRIDGE.md is the registry as a page")
    files = spreadsheet_files()
    loose = [f for f in files if f not in accounted_files(reg)]
    report(["spreadsheet files no workbook or repoOnly row names: " + ", ".join(loose)] if loose else [],
           "every spreadsheet file under manuscript/novel is a Drive tab or says why it is not (%d files)" % len(files))
    ok("%d workbooks, %d tabs" % (len(reg["workbooks"]), sum(len(w["tabs"]) for w in reg["workbooks"])))

    print("Links")
    n, bad = scan_links(reg)
    for f, tab, cell, p, fixed in bad[:12]:
        fail("%s, %s %s: %s" % (f, tab, cell, p))
    if bad:
        fail("%d of %d links are wrong (`links --fix` repairs them)" % (len(bad), n))
    else:
        ok("all %d HYPERLINKs open the row they name" % n)

    print("Pointers into the built book")
    pf, pn = check_pointers(reg, book)
    report(pf, "every `line N` that sits beside a quoted line holds that line")
    for m in pn:
        note(m)

    print("Twins (a CSV and the xlsx that carries the same sheet)")
    report(check_twins(reg), "every CSV agrees with its xlsx twin, cell by cell")

    print("Counts written in text")
    report(check_counts(reg), "the problems sheet's \"N of the M scenes\" is what the scene sheet and its own rows say")

    print("Sheets against the book and each other")
    code, out = run([sys.executable, str(HERE / "sheets_agree.py"), str(book), str(NOVEL), "--map", str(NOVEL / "rising-falling-2026-11-29.csv")])
    last = [l for l in out.splitlines() if "hard disagreements" in l]
    (ok if code == 0 else fail)("sheets_agree.py: " + (last[-1] if last else "no summary line"))
    code, out = run([sys.executable, str(HERE / "scene_sheet.py"), "check", str(book), str(NOVEL / "scene-sheet-2026-11-27.csv")])
    first = out.splitlines()[0] if out else ""
    (ok if code == 0 else fail)("scene_sheet.py check: " + first)

    print("Hand-kept tabs")
    for w in reg["workbooks"]:
        for t in w["tabs"]:
            if t.get("ledger"):
                report(check_ledger(reg, w, t, book), "%s: every scene number holds a quoted line of its row, and every quoted line is in a listed scene" % t["name"])

    print("Drive")
    report(check_sync(reg), "every Drive workbook holds the newest edit and the source files it was verified from")

    print("Notes")
    for msg in check_notes(current_edit()):
        (ok if msg.startswith("ok ") else fail)(msg[3:] if msg.startswith("ok ") else msg)

    if not a.no_regen:
        print("Generators, run again into a copy")
        for msg in check_regen(reg, book):
            (ok if msg.startswith("ok ") else fail)(msg[3:] if msg.startswith("ok ") else msg)

    print("\n%s" % ("%d FAILED" % len(fails) if fails else "ALL PASS"))
    return 1 if fails else 0


def scene_texts(book):
    import scene_sheet
    rows = read_csv_rows(NOVEL / "scene-sheet-2026-11-27.csv")
    head = rows[0]
    live = [r for r in rows[1:] if r[head.index("Opens with")] != "(cut)"]
    sc = scene_sheet.scenes(str(book))
    if len(live) != len(sc):
        raise ValueError("The scene sheet has %d live rows and the book has %d scenes." % (len(live), len(sc)))
    return {str(r[0]): " ".join(" ".join(paras).split()) for r, (_, _, paras) in zip(live, sc)}


def scene_ranges(book):
    """{scene #: (first line, last line)} in the built text, found by walking the scenes in order."""
    import scene_sheet
    lines = [" ".join(l.split()) for l in Path(book).read_text(encoding="utf-8").split("\n")]
    rows = read_csv_rows(NOVEL / "scene-sheet-2026-11-27.csv")
    head = rows[0]
    live = [r for r in rows[1:] if r[head.index("Opens with")] != "(cut)"]
    sc = scene_sheet.scenes(str(book))
    out, cur = {}, 0
    for r, (_, _, paras) in zip(live, sc):
        want = [" ".join(p.split()) for p in paras]
        i = cur
        while i + len(want) <= len(lines) and lines[i:i + len(want)] != want:
            i += 1
        if i + len(want) > len(lines):
            raise ValueError("scene %s is not in the built text where the scene sheet puts it" % r[0])
        out[str(r[0])] = (i + 1, i + len(want))
        cur = i + len(want)
    return out


def normq(s):
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')).strip().lower()


def check_ledger(reg, w, t, book):
    cfg = t["ledger"]
    rows = read_csv_rows(NOVEL / t["source"])
    head = rows[0]
    if cfg["sceneCol"] not in head or cfg["quoteCol"] not in head:
        return ["%s: columns %r and %r are not both in %s" % (t["name"], cfg["sceneCol"], cfg["quoteCol"], t["source"])]
    si, qi = head.index(cfg["sceneCol"]), head.index(cfg["quoteCol"])
    try:
        texts = {k: normq(v) for k, v in scene_texts(book).items()}
    except ValueError as e:
        return ["%s: %s" % (t["name"], e)]
    chapter = {str(r[0]): r[head_scene.index("Chapter")] for r in read_csv_rows(NOVEL / "scene-sheet-2026-11-27.csv")[1:]
               for head_scene in [read_csv_rows(NOVEL / "scene-sheet-2026-11-27.csv")[0]]}
    out = []
    for r in rows[1:]:
        ids = [x.strip() for x in str(r[si] or "").split(",") if x.strip()]
        text = str(r[qi] or "")
        # pair the quote marks left to right first, then drop the short ones: a short quote must not shift the pairing
        quotes = [normq(q) for q in re.split(r'["“”]', text)[1::2]]
        quotes = [q.rstrip(".,;: ") for q in quotes if len(q) >= 12]   # pair first, then drop the short ones as written
        for i in ids:
            if i not in texts:
                out.append("%s, %r: scene %s is not in the scene sheet" % (t["name"], r[0], i))
        for q in quotes:
            where = [i for i, tx in texts.items() if q in tx]
            if not where:
                out.append("%s, %r: the quoted line %r is not in the book" % (t["name"], r[0], q[:60]))
            elif not set(where) & set(ids):
                out.append("%s, %r: %r is in scene %s, not in %s" % (t["name"], r[0], q[:50], ",".join(where[:3]), ",".join(ids)))
        for i in ids:
            if i in texts and not any(q in texts[i] for q in quotes):
                out.append("%s, %r: scene %s holds none of the row's quoted lines" % (t["name"], r[0], i))
        chs = {m for m in re.findall(r"\bCh (\d+)", text)}
        have = {re.match(r"Chapter (\d+)", chapter.get(i, "")).group(1) for i in ids if re.match(r"Chapter (\d+)", chapter.get(i, ""))}
        for c in sorted(chs - have, key=int):
            out.append("%s, %r: the text says Ch %s but no listed scene is in that chapter" % (t["name"], r[0], c))
    return out


def pointer_cfgs(reg):
    for cfg in reg.get("pointers", []):
        w = wb_of(reg, cfg["workbook"])
        t = [x for x in w["tabs"] if x["name"] == cfg["tab"]][0]
        rows = expected(w, t)
        yield cfg, w, t, rows, [str(h) for h in rows[0]]


def as_int(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def col_letter(i):
    return a1(0, i)[:-1]


def check_pointers(reg, book):
    """A `line N` beside a quoted line must hold it. The map's Worst and End lines have no quote beside them; they are reported."""
    lines = [normq(l) for l in Path(book).read_text(encoding="utf-8").split("\n")]
    fails, notes = [], []
    for cfg, w, t, rows, head in pointer_cfgs(reg):
        li = head.index(cfg["lineCol"])
        n = bad = 0
        for ri, r in enumerate(rows[1:], 2):
            if li >= len(r) or r[li] in (None, ""):
                continue
            try:
                line = int(float(r[li]))
            except ValueError:
                continue
            n += 1
            text = lines[line - 1] if 0 < line <= len(lines) else ""
            if "quoteCol" in cfg:
                q = normq(str(r[head.index(cfg["quoteCol"])] or "")).strip(" .,;:\"'…")
                ok = bool(q) and q in text
            else:
                o = normq(str(r[head.index(cfg["opensCol"])] or "")).rstrip(" …").strip()
                ok = bool(o) and o in " ".join(lines[line - 1:line + 2])     # the words can run on into the next paragraph
            if not ok:
                bad += 1
                if bad <= 2:
                    fails.append("%s, %s %s%d: line %d does not hold the line it sits beside" % (w["key"], t["name"], col_letter(li), ri, line))
        if bad:
            how = ("`pointers --fix OUT/v6.txt` moves them" if w["format"] == "xlsx" and "quoteCol" in cfg and w["key"] != "problems"
                   else "regenerate it with problem_scenes.py" if w["key"] == "problems" else "fix the CSV by hand or regenerate it")
            fails.append("%s, %s: %d of %d `%s` pointers do not hold their line (%s)" % (w["key"], t["name"], bad, n, cfg["lineCol"], how))
    sr = reg.get("sceneRange")
    if sr:
        w = wb_of(reg, sr["workbook"])
        t = [x for x in w["tabs"] if x["name"] == sr["tab"]][0]
        rows = expected(w, t)
        head = [str(h) for h in rows[0]]
        try:
            rng = scene_ranges(book)
        except ValueError as e:
            return fails, notes + ["%s, %s: pointers into scenes not checked: %s" % (w["key"], t["name"], e)]
        ii, wi, ei = head.index(sr["idCol"]), head.index(sr["worstCol"]), head.index(sr["endCol"])
        total = wout = eout = 0
        for r in rows[1:]:
            rid = label_id(str(r[ii])) if isinstance(r[ii], str) and r[ii].startswith("=HYPERLINK") and not LINK.match(r[ii]) else (LINK.match(r[ii]).group(5) if isinstance(r[ii], str) and LINK.match(r[ii]) else str(canon(r[ii])))
            if rid not in rng:
                continue
            a_, b_ = rng[rid]
            total += 1
            wv, ev = as_int(r[wi] if wi < len(r) else None), as_int(r[ei] if ei < len(r) else None)
            wout += wv is None or not (a_ <= wv <= b_)
            eout += ev is None or ev != b_
        if wout or eout:
            notes.append("%s, %s: `%s` is outside its own scene for %d of %d scenes and `%s` is not the scene's last line for %d "
                         "(numbers from an older build; no tool reads them, and nothing records the line to move them to)" % (
                             w["key"], t["name"], sr["worstCol"], wout, total, sr["endCol"], eout))
    return fails, notes


def sheet_xml_name(path, sheet_name):
    z = zipfile.ZipFile(path)
    wbx = z.read("xl/workbook.xml").decode("utf-8")
    rels = z.read("xl/_rels/workbook.xml.rels").decode("utf-8")
    m = None
    for cand in re.finditer(r'<sheet [^>]*?name="([^"]*)"[^>]*?r:id="([^"]+)"', wbx):
        if html.unescape(cand.group(1)) == sheet_name:
            m = re.match(r"(.*)", cand.group(2)) and cand
            break
    if not m:
        raise ValueError("no sheet %r in %s" % (sheet_name, path))
    rid = m.group(2)
    t = re.search(r'<Relationship [^>]*Id="%s"[^>]*Target="([^"]+)"' % re.escape(rid), rels) or \
        re.search(r'<Relationship [^>]*Target="([^"]+)"[^>]*Id="%s"' % re.escape(rid), rels)
    return "xl/" + t.group(1).lstrip("/").replace("xl/", "")


def cmd_pointers(a, reg):
    book = Path(a.book).resolve()
    fails, notes = check_pointers(reg, book)
    for m in fails + notes:
        print(("FAIL  " if m in fails else "note  ") + m)
    if not a.fix:
        print("%d pointer problems." % len(fails))
        return 1 if fails else 0
    lines = [normq(l) for l in book.read_text(encoding="utf-8").split("\n")]
    fixed_total = 0
    for cfg, w, t, rows, head in pointer_cfgs(reg):
        if w["format"] != "xlsx" or "quoteCol" not in cfg:
            continue
        if w["key"] == "problems":
            continue                      # written by problem_scenes.py: regenerate it
        li, qi = head.index(cfg["lineCol"]), head.index(cfg["quoteCol"])
        edits = {}
        for ri, r in enumerate(rows[1:], 2):
            old = as_int(r[li] if li < len(r) else None)
            if old is None:
                continue
            q = normq(str(r[qi] or "")).strip(" .,;:\"'\u2026")
            if q and not (0 < old <= len(lines) and q in lines[old - 1]):
                hits = [i + 1 for i, l in enumerate(lines) if q in l]
                if hits:
                    edits[ri] = min(hits, key=lambda h: abs(h - old))
        if not edits:
            continue
        name = sheet_xml_name(NOVEL / w["xlsx"], t["sheet"])

        def one(fname, text, edits=edits, name=name):
            if fname != name:
                return text
            for ri, val in edits.items():
                ref = "%s%d" % (col_letter(li), ri)
                m = re.search(r'<c r="%s"([^>]*)>\s*<v>[^<]*</v>' % ref, text)
                if not m or re.search(r'\bt="(?!n")', m.group(1)):
                    raise ValueError("cell %s of %s is not a plain number cell; that tab was not changed" % (ref, t["sheet"]))
                text = text[:m.start()] + '<c r="%s"%s><v>%d</v>' % (ref, m.group(1), val) + text[m.end():]
            return text
        try:
            patch_xlsx(NOVEL / w["xlsx"], one)
        except ValueError as e:
            print("FAIL  %s: %s" % (w["xlsx"], e))
            return 1
        print("%s, %s: moved %d pointers" % (w["xlsx"], t["name"], len(edits)))
        fixed_total += len(edits)
        # the CSV twin of this tab carries the same column and must move with it
        for tw in reg.get("twins", []):
            if tw["xlsx"] == w["xlsx"] and tw["sheet"] == t["sheet"]:
                raw = (NOVEL / tw["csv"]).read_text(encoding="utf-8", newline="")
                crows = list(csv.reader(io.StringIO(raw)))
                for ri, val in edits.items():
                    crows[ri - 1][li] = str(val)
                buf = io.StringIO()
                csv.writer(buf, lineterminator="\r\n" if "\r\n" in raw else "\n").writerows(crows)
                (NOVEL / tw["csv"]).write_text(buf.getvalue(), encoding="utf-8", newline="")
                print("%s: the same %d pointers moved" % (tw["csv"], len(edits)))
    f2, _ = check_pointers(reg, book)
    print("moved %d; %d pointer problems left." % (fixed_total, len(f2)))
    return 1 if f2 else 0


def twin_diffs(tw):
    c = read_csv_rows(NOVEL / tw["csv"])
    x = read_xlsx_sheet(NOVEL / tw["xlsx"], tw["sheet"])
    head = [str(h) for h in c[0]]
    xhead = [str(h) if h is not None else "" for h in x[0]]
    if xhead[:len(head)] != head:
        return ["%s's header differs from %s, tab %r" % (tw["csv"], tw["xlsx"], tw["sheet"])], c, x
    out = []
    if len(c) != len(x):
        out.append("%s has %d rows and %s, tab %r, has %d" % (tw["csv"], len(c), tw["xlsx"], tw["sheet"], len(x)))
    n = 0
    for ri in range(min(len(c), len(x))):
        for ci in range(len(head)):
            a_ = c[ri][ci] if ci < len(c[ri]) else None
            b_ = x[ri][ci] if ci < len(x[ri]) else None
            if isinstance(b_, str) and b_.startswith("=HYPERLINK"):
                m = LINK.match(b_)
                b_ = m.group(5) if m else b_
            if canon(a_) != canon(b_):
                n += 1
                if n <= 2:
                    out.append("%s %s: csv %r, xlsx %r" % (tw["xlsx"], a1(ri, ci), canon(a_)[:90], canon(b_)[:90]))
    if n:
        out.append("%s and %s, tab %r: %d cells differ" % (tw["csv"], tw["xlsx"], tw["sheet"], n))
    return out, c, x


def check_twins(reg):
    out = []
    for tw in reg.get("twins", []):
        out += twin_diffs(tw)[0]
    return out


def cmd_twins(a, reg):
    bad = 0
    for tw in reg.get("twins", []):
        diffs, c, x = twin_diffs(tw)
        if not diffs:
            print("ok    %s = %s, tab %r" % (tw["csv"], tw["xlsx"], tw["sheet"]))
            continue
        if a.fix and tw.get("syncXlsx"):
            import openpyxl
            from copy import copy
            wb = openpyxl.load_workbook(NOVEL / tw["xlsx"])
            ws = wb[tw["sheet"]]
            for ri, row in enumerate(c, 1):
                for ci, v in enumerate(row, 1):
                    cell = ws.cell(ri, ci)
                    if ri > 1 and cell.value is None and ws.max_row >= 2 and not cell.has_style:
                        cell._style = copy(ws.cell(2, ci)._style)
                    cell.value = None if v in (None, "") else typed(v)
                    if isinstance(cell.value, str):
                        cell.data_type = "s"          # a text cell that starts with = stays text
            if ws.max_row > len(c):
                ws.delete_rows(len(c) + 1, ws.max_row - len(c))
            wb.save(NOVEL / tw["xlsx"])
            print("fixed %s, tab %r from %s" % (tw["xlsx"], tw["sheet"], tw["csv"]))
        else:
            bad += 1
            for d in diffs:
                print("FAIL  " + d)
    return 1 if bad else 0


def check_counts(reg):
    out = []
    w = wb_of(reg, "problems")
    main = [t for t in w["tabs"] if t["name"] == "Problems worked out"][0]
    readme = [t for t in w["tabs"] if t["name"] == "Read me"][0]
    rows = expected(w, main)
    text = " ".join(str(r[0]) for r in expected(w, readme) if r and r[0])
    m = re.search(r"(\d+) of the (\d+) scenes", text)
    if not m:
        return ["problems, Read me: no \"N of the M scenes\" sentence to check"]
    sheet = read_csv_rows(NOVEL / "scene-sheet-2026-11-27.csv")
    head = sheet[0]
    i16 = next(k for k, r in enumerate(sheet) if str(r[head.index("Chapter")]).startswith("Chapter 16"))
    live = sum(1 for r in sheet[i16:] if r[head.index("Opens with")] != "(cut)")
    if int(m.group(1)) != len(rows) - 1:
        out.append("problems, Read me says %s scenes where people work a problem out; the tab has %d rows" % (m.group(1), len(rows) - 1))
    if int(m.group(2)) != live:
        out.append("problems, Read me says %s scenes from Chapter 16 on; the scene sheet has %d live scenes there" % (m.group(2), live))
    return out


def check_sync(reg):
    out, cur = [], current_edit()
    for w in reg["workbooks"]:
        st = state_of(w, cur)
        if st != "current":
            out.append("%s: %s" % (w["key"], st))
        for dep in w.get("dependsOn", []):
            if wb_of(reg, dep)["heldAt"] < w["heldAt"]:
                out.append("%s holds edit %d but %s, whose rows its links open, holds edit %d" % (w["key"], w["heldAt"], dep, wb_of(reg, dep)["heldAt"]))
    return out


def check_notes(cur):
    out = []
    proc = (NOVEL / "EDIT-LOGGING-PROCEDURE.md").read_text(encoding="utf-8")
    m = re.search(r"## Where things stand \(edit (\d+)", proc)
    out.append(("ok " if m and int(m.group(1)) == cur else "") + "EDIT-LOGGING-PROCEDURE.md's newest \"Where things stand\" is edit %s (ops.py: %d)" % (m.group(1) if m else "?", cur))
    todo = (NOVEL / "TODO.md").read_text(encoding="utf-8")
    m = re.search(r"\*\*Next edit: (\d+)\.\*\*", todo)
    out.append(("ok " if m and int(m.group(1)) == cur + 1 else "") + "TODO.md says the next edit is %s (should be %d)" % (m.group(1) if m else "?", cur + 1))
    wb = REPO.parent / "_workbench"
    for rel, what in (("STATE.md", "STATE.md"), ("sessions/LOG.md", "the newest LOG.md entry")):
        p = wb / rel
        if not p.exists():
            out.append("ok _workbench/%s is not here; not checked" % rel)
            continue
        txt = p.read_text(encoding="utf-8")
        if rel.endswith("LOG.md"):
            txt = txt.split("\n## ", 2)[1] if "\n## " in txt else txt
        found = re.findall(r"next edit (\d+)", txt, flags=re.I)
        good = found and int(found[0]) == cur + 1
        out.append(("ok " if good else "") + "%s says next edit %s (should be %d)" % (what, found[0] if found else "nothing", cur + 1))
    return out


def xlsx_all_rows(path):
    import openpyxl
    wb = openpyxl.load_workbook(path)
    return {ws.title: trim([list(r) for r in ws.iter_rows(values_only=True)]) for ws in wb.worksheets}


def check_regen(reg, book):
    out = []
    tmp = Path(tempfile.mkdtemp(prefix="sheets-regen-"))
    try:
        shutil.copytree(NOVEL, tmp / "novel", ignore=shutil.ignore_patterns("*.pdf", "pictures-*"))
        for g in reg["regen"]:
            if g.get("special") == "problem_scenes":
                csv_out, xlsx_out = tmp / "pc.csv", tmp / "pc.xlsx"
                code, text = run([sys.executable, str(HERE / "problem_scenes.py"), str(book), str(csv_out), str(xlsx_out), "--edit", str(current_edit())])
                if code:
                    out.append("problem_scenes.py failed: %s" % (text.strip().splitlines()[-1] if text.strip() else ""))
                    continue
                same_csv = (NOVEL / g["csv"]).read_bytes() == csv_out.read_bytes()
                same_x = xlsx_all_rows(NOVEL / g["xlsx"]) == xlsx_all_rows(xlsx_out)
                out.append(("ok " if same_csv else "") + "%s %s what problem_scenes.py writes now" % (g["csv"], "is" if same_csv else "differs from"))
                out.append(("ok " if same_x else "") + "%s %s what problem_scenes.py writes now (cell by cell)" % (g["xlsx"], "is" if same_x else "differs from"))
                continue
            cmd = [sys.executable, str(HERE / g["cmd"][0])] + g["cmd"][1:] + [str(book), str(tmp / "novel")] + g["args"]
            code, text = run(cmd)
            if code:
                out.append("%s failed: %s" % (" ".join(g["cmd"]), text.strip().splitlines()[-1] if text.strip() else ""))
                continue
            for f in g["writes"]:
                same = (NOVEL / f).read_bytes() == (tmp / "novel" / f).read_bytes()
                out.append(("ok " if same else "") + "%s %s" % (f, "is what %s writes now" % " ".join(g["cmd"]) if same else "differs from what %s writes now" % " ".join(g["cmd"])))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return out


# ---------------------------------------------------------------- staging

def stage_name(name):
    """The tab's name inside the upload file: an xlsx sheet name cannot hold [ ] : * ? / \\ and is 31 characters at most."""
    return re.sub(r"[\[\]:*?/\\]", "-", name)[:31]


def typed(v):
    s = str(v)
    if re.match(r"^-?(0|[1-9]\d*)$", s) and len(s) < 16:
        return int(s)
    return v


def build_csv_xlsx(w, out, novel=NOVEL):
    import openpyxl
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for t in w["tabs"]:
        if not t.get("source"):
            continue
        ws = wb.create_sheet(stage_name(t["name"]))
        for r in expected(w, t, novel):
            row = []
            for v in r:
                row.append(None if v in (None, "") else typed(v))
            ws.append(row)
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str):
                    c.data_type = "s"          # a text cell that starts with = stays text
        ws.freeze_panes = "A2"
    wb.save(out)


def cmd_stage(a, reg):
    w = wb_of(reg, a.key)
    out = Path(a.outdir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    f = out / ("%s-edit-%d.xlsx" % (w["key"], a.edit or current_edit()))
    edit = a.edit or current_edit()
    if w["format"] == "csv":
        build_csv_xlsx(w, f)
    else:
        shutil.copy(NOVEL / w["xlsx"], f)
    sha = hashlib.sha256(f.read_bytes()).hexdigest()
    mime = "application/vnd.google-apps.spreadsheet" if False else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    if w["mode"] == "remake":
        title = title_for(w, edit)
        parent = reg["driveFolders"][w.get("folder", "publication")]
    else:
        title = "OLD: staging copy (%s at edit %d)" % (w["key"], edit)
        parent = reg["driveFolders"]["olderBuilds"]
    print(json.dumps({
        "file": str(f),
        "tool": "mcp__Google_Drive__create_file",
        "title": title,
        "contentMimeType": mime,
        "base64Content": "sha256:%s:%s" % (sha, f),
        "parentId": parent,
        "propFields": PROP_FIELDS,
        "readFields": READ_FIELDS + ([PAD_FIELD] if w.get("padRead") else []),
        "note": ("the new Sheet is the workbook (mode remake): retitle the old one OLD: ... (newer: NEWID) and move it to Older builds"
                 if w["mode"] == "remake" else
                 "the new Sheet is only the staging copy: copy its tabs into %s, then it stays in Older builds" % w["id"]),
    }, indent=2))
    return 0


def tab_ids(path):
    d = json.load(open(path, encoding="utf-8"))
    d = d.get("content", d)
    return {s["properties"]["title"]: s["properties"] for s in d["sheets"]}


def cmd_copies(a, reg):
    w = wb_of(reg, a.key)
    if w["mode"] == "remake":
        sys.exit("%s is remade whole; nothing is copied tab by tab." % w["key"])
    ids = tab_ids(a.staging)
    calls = []
    for t in w["tabs"]:
        if not (t.get("source") or t.get("sheet")):
            continue
        sn = stage_name(t["name"])
        if sn not in ids:
            sys.exit("The staging Sheet has no tab %r. It has: %s" % (sn, ", ".join(ids)))
        calls.append({"tool": "mcp__Google_Sheets__copy_sheet_to_another_spreadsheet", "tab": t["name"],
                      "spreadsheetId": "<STAGING SHEET ID>", "sheetId": ids[sn]["sheetId"],
                      "destinationSpreadsheetId": w["id"]})
    print(json.dumps(calls, indent=2))
    return 0


def cmd_plan(a, reg):
    w = wb_of(reg, a.key)
    if w["mode"] == "remake":
        sys.exit("%s is remade whole; there is no update_spreadsheet plan." % w["key"])
    edit = a.edit or current_edit()
    ids = tab_ids(a.target)
    stray = sorted(n for n in ids if n.startswith("Copy of"))
    want_copies = sorted("Copy of " + stage_name(t["name"]) for t in w["tabs"] if t.get("source") or t.get("sheet"))
    if stray != want_copies:
        sys.exit("The target has these 'Copy of' tabs: %s. It should have exactly: %s. Delete a leftover (it is only a copy) or copy again." % (stray, want_copies))
    requests = []
    for t in w["tabs"]:
        if not (t.get("source") or t.get("sheet")):
            continue
        live = ids.get(t["name"])
        if not live or live["sheetId"] != t["gid"]:
            sys.exit("Tab %r is not at gid %s in the target (it is %s)." % (t["name"], t["gid"], live and live["sheetId"]))
        cname = "Copy of " + stage_name(t["name"])
        copies = [p for n, p in ids.items() if n == cname]
        if len(copies) != 1:
            sys.exit("Expected one %r in the target, found %d. Delete a stray one (it is only a copy) or copy again." % (cname, len(copies)))
        cp = copies[0]
        rows = expected(w, t)
        nr, nc = len(rows), max((len(r) for r in rows), default=0)
        g = live.get("gridProperties", {})
        rc, cc = g.get("rowCount", 1000), g.get("columnCount", 26)
        if nr > rc:
            requests.append({"appendDimension": {"sheetId": t["gid"], "dimension": "ROWS", "length": nr - rc + 50}})
            rc = nr + 50
        if nc > cc:
            requests.append({"appendDimension": {"sheetId": t["gid"], "dimension": "COLUMNS", "length": nc - cc}})
            cc = nc
        requests.append({"repeatCell": {"range": {"sheetId": t["gid"], "startRowIndex": 0, "endRowIndex": rc, "startColumnIndex": 0, "endColumnIndex": cc},
                                         "cell": {}, "fields": "userEnteredValue"}})
        requests.append({"copyPaste": {"source": {"sheetId": cp["sheetId"], "startRowIndex": 0, "endRowIndex": nr, "startColumnIndex": 0, "endColumnIndex": nc},
                                        "destination": {"sheetId": t["gid"], "startRowIndex": 0, "endRowIndex": nr, "startColumnIndex": 0, "endColumnIndex": nc},
                                        "pasteType": "PASTE_NORMAL" if t.get("paste") == "normal" else "PASTE_VALUES"}})
        requests.append({"deleteSheet": {"sheetId": cp["sheetId"]}})
    requests.append({"updateSpreadsheetProperties": {"properties": {"title": title_for(w, edit)}, "fields": "title"}})
    print(json.dumps({"tool": "mcp__Google_Sheets__update_spreadsheet", "spreadsheetId": w["id"], "requests": requests}))
    return 0


# ---------------------------------------------------------------- verify and record

def cmd_verify(a, reg):
    w = wb_of(reg, a.key)
    edit = a.edit or current_edit()
    novel = Path(a.novel) if a.novel else NOVEL
    title, tabs = parse_read(a.read)
    problems = []
    report = {"key": w["key"], "edit": edit, "tabs": {}, "readSha256": sha(a.read),
              "sources": {f: sha(novel / f) for f in source_files(w)}}
    want_title = title_for(w, edit)
    if title != want_title:
        problems.append("title is %r, should be %r" % (title, want_title))
    targets = link_targets(reg, novel)
    compared = differ = 0
    want_tabs = [t["name"] for t in w["tabs"]]
    for n in tabs:
        if n not in want_tabs:
            problems.append("Drive has a tab %r that the registry does not list%s" % (n, " (a leftover copy: delete it)" if n.startswith("Copy of") else ""))
    if [n for n in tabs if n in want_tabs] != want_tabs:
        problems.append("the tabs are in this order in Drive: %s; the registry has: %s" % (", ".join(n for n in tabs if n in want_tabs), ", ".join(want_tabs)))
    for t in w["tabs"]:
        src = t.get("source") or t.get("sheet")
        live = tabs.get(t["name"])
        if not live:
            problems.append("tab %r is not in Drive" % t["name"])
            continue
        if w["mode"] != "remake" and live["gid"] != t["gid"]:
            problems.append("tab %r has gid %s in Drive, the registry says %s" % (t["name"], live["gid"], t["gid"]))
        if not src:
            continue
        if not live["has_data"]:
            problems.append("the read has no cell data for %r (ask for includeGridData)" % t["name"])
            continue
        rows = expected(w, t, novel)
        exp = {}
        for ri, r in enumerate(rows):
            for ci, v in enumerate(r):
                if v in (None, ""):
                    continue
                is_formula = w["format"] == "xlsx" and isinstance(v, str) and v.startswith("=")
                exp[(ri, ci)] = ("f", v) if is_formula else ("v", canon(v))
        diffs = []
        for k in sorted(set(exp) | set(live["cells"])):
            e, g = exp.get(k), live["cells"].get(k)
            same = e is not None and g is not None and e[0] == g[0] and (fnorm(e[1]) == fnorm(g[1]) if e[0] == "f" else e[1] == g[1])
            compared += 1
            if not same:
                diffs.append((k, e, g))
        differ += len(diffs)
        report["tabs"][t["name"]] = {"rows": len(rows), "differ": len(diffs)}
        if diffs:
            problems.append("tab %r: %d cells differ" % (t["name"], len(diffs)))
            for (r, c), e, g in diffs[:5]:
                short = lambda x: "(empty)" if x is None else ("%s %s" % (x[0], x[1][:70]))
                problems.append("    %s: repo %s | Drive %s" % (a1(r, c), short(e), short(g)))
        for (r, c), g in live["cells"].items():
            if g[0] == "f" and g[1].startswith("=HYPERLINK"):
                m = LINK.match(g[1])
                p = check_link(m, targets) if m else "a HYPERLINK the bridge cannot read"
                if p:
                    problems.append("tab %r %s: link %s" % (t["name"], a1(r, c), p))
    report.update({"ok": not problems, "cellsCompared": compared, "differ": differ, "problems": problems,
                   "gids": {n: tabs[n]["gid"] for n in tabs}})
    for p in problems:
        print("  " + p)
    print("%s at edit %d: %d cells compared, %d differ, %s" % (w["key"], edit, compared, differ, "PASS" if not problems else "%d problems" % len(problems)))
    if a.json:
        json.dump(report, open(a.json, "w"), indent=2)
    return 0 if not problems else 1


def cmd_record(a, reg):
    w = wb_of(reg, a.key)
    v = json.load(open(a.verified))
    if not v.get("ok") or v.get("key") != w["key"] or v.get("edit") != a.edit:
        sys.exit("The verify result is not a pass for %s at edit %d. Nothing recorded." % (w["key"], a.edit))
    if v.get("readSha256") != sha(a.read):
        sys.exit("%s is not the read that %s was verified from. Nothing recorded." % (a.read, a.verified))
    for dep in w.get("dependsOn", []):
        if wb_of(reg, dep)["heldAt"] < a.edit:
            sys.exit("%s links into %s, which holds edit %d, not %d. Bring %s up first. Nothing recorded." % (w["key"], dep, wb_of(reg, dep)["heldAt"], a.edit, dep))
    _, tabs = parse_read(a.read)
    if w["mode"] == "remake":
        if not a.id:
            sys.exit("A remade workbook needs --id NEWID (the new Sheet's id). Nothing recorded.")
        for t in w["tabs"]:
            t["gid"] = tabs[t["name"]]["gid"]
    w["heldAt"] = a.edit
    w["sources"] = v["sources"]
    if a.id:
        w["id"] = a.id
    save_reg(reg)
    (NOVEL / "SHEETS-BRIDGE.md").write_text(export_text(reg), encoding="utf-8")
    print("recorded: %s holds edit %d (%s); SHEETS-BRIDGE.md rewritten" % (w["key"], a.edit, w["id"]))
    return 0


# ---------------------------------------------------------------- export

def export_text(reg):
    L = ["# sheets-bridge: the sheets in Drive and the files that make them", "",
         "Generated by `python3 manuscript/tools/edits-v6/sheets_bridge.py export md` from `manuscript/novel/sheets-bridge.json` (`record` rewrites it). Do not edit by hand. `python3 manuscript/tools/edits-v6/sheets_bridge.py status` says which are behind the newest edit.", "",
         "| Sheet | Holds edit | Drive id | Tabs |", "|---|---|---|---|"]
    for w in reg["workbooks"]:
        L.append("| %s | %d | [%s](https://docs.google.com/spreadsheets/d/%s/edit) | %d |" % (w["key"], w["heldAt"], w["id"], w["id"], len(w["tabs"])))
    for w in reg["workbooks"]:
        L += ["", "## %s" % title_for(w, w["heldAt"]), "",
              "Drive id `%s`; mode: %s; made from: %s." % (w["id"], w["mode"], ", ".join("`%s`" % f for f in source_files(w))), "",
              "| Tab | gid | Made by |", "|---|---|---|"]
        for t in w["tabs"]:
            L.append("| %s | %s | %s |" % (t["name"], t["gid"], t.get("made", "")))
    L += ["", "## Files that are not Drive tabs", ""]
    for r in reg["repoOnly"]:
        L.append("- `%s`: %s" % (r["file"], r["why"]))
    L += ["", "## Bringing a workbook up to date", "",
          "See the top of `manuscript/tools/edits-v6/sheets_bridge.py`: `stage`, upload, `copies`, `plan`, send, read back, `verify`, `record`.", ""]
    return "\n".join(L)


def cmd_export(a, reg):
    sys.stdout.write(export_text(reg))
    return 0


# ---------------------------------------------------------------- selftest

def cmd_selftest(a, reg):
    import openpyxl
    tmp = Path(tempfile.mkdtemp(prefix="sheets-selftest-"))
    try:
        nov = tmp / "novel"
        nov.mkdir()
        (nov / "a.csv").write_text('#,Text,N\n1,"=not a formula, text",12\n2,"two\nlines",3.5\n', encoding="utf-8")
        w = {"key": "t", "title": "T", "titleTemplate": "{base} (edits 1 to {edit})", "id": "X", "heldAt": 1, "mode": "in-place",
             "format": "csv", "tabs": [{"name": "A", "gid": 7, "source": "a.csv"}]}
        # stage keeps a leading = as text and typed integers as numbers
        build_csv_xlsx(w, tmp / "s.xlsx", nov)
        ws = openpyxl.load_workbook(tmp / "s.xlsx")["A"]
        assert ws["B2"].data_type == "s" and ws["A2"].value == 1 and ws["C3"].value == "3.5", "stage typing"
        # a faithful read passes; a changed cell and a stray cell are found
        def read(cells, title="T (edits 1 to 9)"):
            rows = {}
            for (r, c), v in cells.items():
                rows.setdefault(r, {})[c] = v
            rd = [{"values": [rows.get(r, {}).get(c, {}) for c in range(max(rows[r]) + 1)]} for r in range(max(rows) + 1) if r in rows]
            grid = {"rowData": [{"values": [rows[r].get(c, {}) for c in range(3)]} if r in rows else {} for r in range(max(rows) + 1)]}
            return {"content": {"properties": {"title": title}, "sheets": [{"properties": {"sheetId": 7, "title": "A", "gridProperties": {"rowCount": 1000, "columnCount": 26}}, "data": [grid]}]}}
        S = lambda s: {"userEnteredValue": {"stringValue": s}}
        N = lambda n: {"userEnteredValue": {"numberValue": n}}
        good = {(0, 0): S("#"), (0, 1): S("Text"), (0, 2): S("N"), (1, 0): N(1), (1, 1): S("=not a formula, text"), (1, 2): N(12),
                (2, 0): N(2), (2, 1): S("two\nlines"), (2, 2): N(3.5)}
        reg2 = {"workbooks": [w], "driveFolders": {}, "regen": [], "repoOnly": []}

        class A: pass
        def run_verify(cells, title="T (edits 1 to 9)"):
            p = tmp / "r.json"
            json.dump(read(cells, title), open(p, "w"))
            args = A(); args.key = "t"; args.read = str(p); args.edit = 9; args.novel = str(nov); args.json = None
            import contextlib, io
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = cmd_verify(args, reg2)
            return code, buf.getvalue()
        assert run_verify(good)[0] == 0, "a faithful read should pass"
        bad = dict(good); bad[(1, 2)] = N(13)
        code, out = run_verify(bad); assert code == 1 and "C2" in out, "a changed cell should fail"
        stray = dict(good); stray[(5, 0)] = S("left over")
        assert run_verify(stray)[0] == 1, "a stray cell should fail"
        assert run_verify(good, "T (edits 1 to 8)")[0] == 1, "a wrong title should fail"
        # the link check finds a wrong row and the fix rewrites only that
        targets = {("W", "5"): ["#", "1", "2", "3"]}
        m = LINK.match('=HYPERLINK("https://docs.google.com/spreadsheets/d/W/edit#gid=5&range=A2","3")')
        assert check_link(m, targets) and "row 4" in check_link(m, targets), "a wrong link row should be found"
        m = LINK.match('=HYPERLINK("https://docs.google.com/spreadsheets/d/W/edit#gid=5&range=A4","3")')
        assert check_link(m, targets) is None
        # xlsx patch: change one HYPERLINK row, nothing else
        wb = openpyxl.Workbook(); sh = wb.active; sh.title = "S"
        sh["A1"] = '=HYPERLINK("https://docs.google.com/spreadsheets/d/W/edit#gid=5&range=A2","3")'
        sh["B1"] = "keep"
        wb.save(tmp / "l.xlsx")
        assert fix_links_in_xlsx(tmp / "l.xlsx", targets) == 1
        sh = openpyxl.load_workbook(tmp / "l.xlsx")["S"]
        assert "range=A4" in sh["A1"].value and sh["B1"].value == "keep", "link fix"
        assert canon(6) == canon("6.0") == canon(6.0) == "6"
        assert canon("6.4%") == canon("6.40%") == canon(0.064) == "0.064" and canon("100%") == "1", "percent text and percent numbers agree"
        assert stage_name("Desires: characters") == "Desires- characters" and stage_name("Plain") == "Plain"
        wc = {"key": "c", "title": "C", "titleTemplate": "{base} (edits 1 to {edit})", "id": "X", "heldAt": 1, "mode": "in-place",
              "format": "csv", "tabs": [{"name": "Money: figures", "gid": 9, "source": "a.csv"}]}
        build_csv_xlsx(wc, tmp / "c.xlsx", nov)
        assert openpyxl.load_workbook(tmp / "c.xlsx").sheetnames == ["Money- figures"], "a colon in a tab name must not stop staging"
        assert fnorm('=SUM( A1 , B1 )') == fnorm('=SUM(A1,B1)') and fnorm('=A1&" "&B1') != fnorm('=A1&""&B1'), "spaces count inside quotes only"
        assert LINK.match('=HYPERLINK( "https://docs.google.com/spreadsheets/d/W/edit#gid=5&range=A4" , "3" )'), "a link with spaces is still a link"
        # an extra tab in Drive (a leftover "Copy of") and a changed tab order are problems
        extra = read(good)
        extra["content"]["sheets"].append({"properties": {"sheetId": 8, "title": "Copy of A", "gridProperties": {"rowCount": 1000, "columnCount": 26}}, "data": [{"rowData": [{"values": [S("x")]}]}]})
        json.dump(extra, open(tmp / "r.json", "w"))
        args = A(); args.key = "t"; args.read = str(tmp / "r.json"); args.edit = 9; args.novel = str(nov); args.json = None
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = cmd_verify(args, reg2)
        assert code == 1 and "leftover copy" in buf.getvalue(), "an extra tab should fail"
        # a record needs the very read that was verified
        rd = tmp / "r1.json"; json.dump(read(good), open(rd, "w"))
        args = A(); args.key = "t"; args.read = str(rd); args.edit = 9; args.novel = str(nov); args.json = str(tmp / "v.json")
        with contextlib.redirect_stdout(io.StringIO()):
            assert cmd_verify(args, reg2) == 0
        v = json.load(open(tmp / "v.json"))
        assert v["readSha256"] == sha(rd) and v["sources"] == {"a.csv": sha(nov / "a.csv")}, "verify ties itself to the read and the sources"
        print("selftest: 17 checks pass")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("status"); s.add_argument("--strict", action="store_true")
    s = sp.add_parser("check"); s.add_argument("book"); s.add_argument("--no-regen", action="store_true")
    s = sp.add_parser("pointers"); s.add_argument("book"); s.add_argument("--fix", action="store_true")
    s = sp.add_parser("twins"); s.add_argument("--fix", action="store_true")
    s = sp.add_parser("links"); s.add_argument("--fix", action="store_true")
    s = sp.add_parser("stage"); s.add_argument("key"); s.add_argument("outdir"); s.add_argument("--edit", type=int)
    s = sp.add_parser("copies"); s.add_argument("key"); s.add_argument("staging")
    s = sp.add_parser("plan"); s.add_argument("key"); s.add_argument("target"); s.add_argument("--edit", type=int)
    s = sp.add_parser("verify"); s.add_argument("key"); s.add_argument("read"); s.add_argument("--edit", type=int); s.add_argument("--json"); s.add_argument("--novel")
    s = sp.add_parser("record"); s.add_argument("key"); s.add_argument("--edit", type=int, required=True); s.add_argument("--verified", required=True); s.add_argument("--read", required=True); s.add_argument("--id")
    s = sp.add_parser("export"); s.add_argument("what", choices=["md"])
    sp.add_parser("selftest")
    a = ap.parse_args()
    reg = load_reg() if a.cmd != "selftest" else None
    fn = {"status": cmd_status, "check": cmd_check, "links": cmd_links, "pointers": cmd_pointers, "twins": cmd_twins, "stage": cmd_stage, "copies": cmd_copies, "plan": cmd_plan,
          "verify": cmd_verify, "record": cmd_record, "export": cmd_export, "selftest": cmd_selftest}[a.cmd]
    sys.exit(fn(a, reg))


if __name__ == "__main__":
    main()
