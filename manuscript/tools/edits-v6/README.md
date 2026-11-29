# Moved on 29 Nov 2026

These tools are now in `manuscript/tools/book/`, and the build is `build_book.py` (it was `make_v6.py`). It writes
`book.txt`, `book.docx`, `book-read.json` and `build.json` (it wrote `v6.txt` whatever version it built). The version,
the base Doc and the file names are in `manuscript/tools/book/version.py`. CT, 29 Nov: "remove ambiguous naming, and
use variables / constants to help keep track of version bumps and edit correctly across versions."

Old name to new name: `REFERENCE.md`, "Names before 29 Nov". The state before the move is on the branch
`backup/2026-11-29-before-renaming`.
