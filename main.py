#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-By Black Opium Recipe - make.fun program/v1 entry.

Writes one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local checks). Runs on Python 3.13, standard library only; no network.
The text is validated against the competition gate BEFORE anything is
written: a missing/blank text or a text over the character limit fails
loudly (a clear message and a non-zero exit) instead of leaving a bad
file behind a success exit code.
"""
import os
import sys
from pathlib import Path

TEXT = "Inspired-by (not affiliated) 30g batch: 22.0g perfumer's alcohol, 3.0g dipropylene glycol, 1.2g vanillin (10% in DPG), 0.8g coffee absolute diluted 10% in DPG, 0.7g jasmine absolute diluted 10%, 0.6g orange blossom absolute diluted 10%, 0.5g pear ester (ethyl 2-methylbutyrate, 1% in DPG), 0.3g pink pepper oil diluted 10%, 0.5g patchouli oil diluted 10%, 0.4g cedarwood oil diluted 10%. Steps: weigh DPG and diluted materials into a clean glass bottle, add alcohol last, cap and shake 1 minute. Rest in a dark cupboard, shake daily; macerate 3-4 weeks, then chill 24h and paper-filter if cloudy; cure 1 more week. Safety: patch-test a drop on the inner elbow, wait 24h; stop if red or itchy. Keep away from eyes, broken skin, children and flames; do not ingest. Dilutions keep strong materials beginner-safe; if any material smells harsh, halve it next batch."
MAX_CHARS = 1000
MAX_WORDS = None
OUT_NAME = "entry.txt"
MARKERS = ()


def gate_error(text: str) -> str | None:
    """Return an error message if text fails the competition gate, else None."""
    if not text.strip():
        return "gate: text is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"gate: text is {len(text.split())} words, over the {MAX_WORDS} limit"
    for marker in MARKERS:
        if marker not in text:
            return f"gate: text is missing required element {marker!r}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"gate: text is not valid UTF-8: {exc}"
    return None


def write_entry(text: str, out_dir: str) -> int:
    """Write text plus a trailing newline to out_dir/entry.txt, then verify it."""
    path = Path(out_dir) / OUT_NAME
    tmp_path = path.with_suffix(".txt.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path.write_bytes((text + "\n").encode("utf-8"))
        tmp_path.chmod(0o644)
        tmp_path.replace(path)
    except OSError as exc:
        print(f"error: could not write {path}: {exc}", file=sys.stderr)
        try:
            tmp_path.unlink()
        except OSError:
            pass
        return 1
    with open(path, encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != text + "\n":
        print(f"error: wrote {path} but contents do not match", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main() -> int:
    error = gate_error(TEXT)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return write_entry(TEXT, out_dir)


if __name__ == "__main__":
    raise SystemExit(main())
