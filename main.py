"""Funniest One-Line World Prediction for 2030 — make.fun entry.

Plain-text one-liner (max 180 chars). Prints the entry and best-effort
writes it to the grader output path. Always exits 0.
"""

import os
import sys

ENTRY = (
    "In 2030, our thermostat will hold 72° on its own, Mom will nudge "
    "it to 74° by phone, and Dad will still ask each morning, "
    "'Who touched this?'"
)

MAX_CHARS = 180


def validate(entry):
    """Soft validation: report problems, never raise."""
    problems = []
    if not entry or not entry.strip():
        problems.append("empty entry")
    if len(entry) > MAX_CHARS:
        problems.append("over %d chars" % MAX_CHARS)
    if "\n" in entry.strip():
        problems.append("not one line")
    return problems


def read_input_hint():
    """Best-effort peek at the grader input; the entry is fixed text."""
    for path in (os.environ.get("INPUT_PATH"), "/input", "/input/input.txt"):
        if not path:
            continue
        try:
            if os.path.isfile(path):
                with open(path, encoding="utf-8", errors="ignore") as fh:
                    return fh.read(4096)
        except OSError:
            continue
    return ""


def candidate_outputs(argv):
    paths = []
    if len(argv) > 1 and argv[1]:
        paths.append(argv[1])
    env = os.environ.get("OUTPUT_PATH") or os.environ.get("OUTPUT")
    if env:
        paths.append(env)
    paths.append("/output/output.txt")
    paths.append("/output")
    paths.append(os.path.join(os.getcwd(), "output.txt"))
    return paths


def write_entry(entry, argv):
    for out in candidate_outputs(argv):
        try:
            parent = os.path.dirname(out)
            if parent and not os.path.isdir(parent):
                continue
            if os.path.isdir(out):
                continue
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(entry + "\n")
            try:
                os.chmod(out, 0o644)
            except OSError:
                pass
            return out
        except OSError:
            continue
    return None


def main(argv):
    read_input_hint()
    problems = validate(ENTRY)
    if problems:
        print("warning: " + "; ".join(problems), file=sys.stderr)
    print(ENTRY, flush=True)
    try:
        write_entry(ENTRY, argv)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
