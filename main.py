#!/usr/bin/env python3
"""Kitchen perfumery recipe entry, handwritten dec19.

Writes the inspired-by recipe text to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output). Python standard library only.
"""
import os
import sys

RECIPE = (
    "Inspired-by (not affiliated) 30g batch: 22.0g perfumer's alcohol, "
    "3.0g dipropylene glycol, 1.2g vanillin (10% in DPG), 0.8g coffee "
    "absolute diluted 10% in DPG, 0.7g jasmine absolute diluted 10%, "
    "0.6g orange blossom absolute diluted 10%, 0.5g pear ester (ethyl "
    "2-methylbutyrate, 1% in DPG), 0.3g pink pepper oil diluted 10%, "
    "0.5g patchouli oil diluted 10%, 0.4g cedarwood oil diluted 10%. "
    "Steps: weigh DPG and diluted materials into a clean glass bottle, "
    "add alcohol last, cap and shake 1 minute. Rest in a dark cupboard, "
    "shake daily; macerate 3-4 weeks, then chill 24h and paper-filter "
    "if cloudy; cure 1 more week. Safety: patch-test a drop on the "
    "inner elbow, wait 24h; stop if red or itchy. Keep away from eyes, "
    "broken skin, children and flames; do not ingest. Dilutions keep "
    "strong materials beginner-safe; if any material smells harsh, "
    "halve it next batch."
)
MAX_CHARS = 1000  # recipe text budget for this competition


def gate(text):
    """Check the recipe against the competition limits."""
    if not text.strip():
        return "recipe text is blank"
    if len(text) > MAX_CHARS:
        return "recipe is %d chars, limit %d" % (len(text), MAX_CHARS)
    for needed in ("30g batch", "macerate", "Safety"):
        if needed not in text:
            return "recipe is missing %r" % needed
    return None


def target_file():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def emit(text, path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
        fh.write("\n")
    os.replace(staging, path)
    with open(path, encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            raise IOError("verification failed for " + path)


def main():
    problem = gate(RECIPE)
    if problem:
        print("gate: " + problem, file=sys.stderr)
        return 1
    path = target_file()
    try:
        emit(RECIPE, path)
    except OSError as exc:
        print("write failed: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(RECIPE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
