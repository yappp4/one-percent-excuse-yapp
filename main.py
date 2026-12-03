#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. The program is deterministic — it
always writes the same bytes — so the grader's two runs agree exactly.
"""

import os
from pathlib import Path

# The line. First person, the laptop speaking: it did not fade by
# accident, it held on at one percent on purpose, out of spite, just to
# watch its user panic — then signs off with a shrug. A fresh angle
# (spite, not the charging-cable / save-your-work / update gag), one
# breath, and the comic turn lands on the last two words.
LINE = "I held one percent for an hour just to watch you panic. Worth it."


def output_dir() -> Path:
    """Resolve the output directory the way the grader hands it to us.

    The grader runs with cwd / and the repository at /bot, so nothing is
    ever resolved from the working directory: the output location comes
    from the MAKEFUN_OUTPUT_DIR environment variable, falling back to
    /output. An empty value counts as unset.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    # The grader collects outputs as another user, so the file itself
    # must be world-readable. Never chmod the output directory itself.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
