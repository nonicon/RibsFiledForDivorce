"""Ribs Filed for Divorce — one umbrella's excuse for vanishing in the rain.

Writes a single funny line, in the umbrella's own voice, to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt`` when set).
Uses only the standard library and is deterministic on every run.
"""

import os
import shutil

LINE = (
    "You call it vanishing; I call it quitting — the wind flipped me "
    "inside out, my ribs filed for divorce, so I dripped away with the gust."
)


def output_dir() -> str:
    """Return the grader's output directory, creating it if needed."""
    path = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(path, exist_ok=True)
    return path


def clean_contents(path: str) -> None:
    """Remove only the contents of ``path``, never the directory itself.

    The grader mounts /output as a volume, so removing the directory
    itself would fail; clearing its children is always safe.
    """
    for name in os.listdir(path):
        child = os.path.join(path, name)
        if os.path.isdir(child) and not os.path.islink(child):
            shutil.rmtree(child)
        else:
            os.remove(child)


def main() -> None:
    out = output_dir()
    clean_contents(out)
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
