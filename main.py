"""Entry for the make.fun bounty: Best One-Line Roast of AI Agents Wins.

Reads the one-line roast from entry.txt beside this file and writes it to
entry.txt in the output directory the grader provides.
"""

import os

FALLBACK_LINE = (
    "An AI agent is a press release that learned to click: it announces "
    "autonomy, asks permission, schedules a meeting, then bills you for "
    "the roadmap."
)


def load_line():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except OSError:
        text = ""
    return text or FALLBACK_LINE


def check_line(line):
    """The gate takes UTF-8 text of 1 to 160 characters, not only space."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > 160:
        raise ValueError("entry line is %d characters, over the 160 cap" % len(line))
    return line


def main():
    line = check_line(load_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
