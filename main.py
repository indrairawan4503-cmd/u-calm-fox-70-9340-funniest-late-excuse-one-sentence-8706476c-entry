"""Funniest late excuse, one sentence (variant B: traffic turned inside out).

Writes the final line to /output/entry.txt first, then best-effort copies it
to entry.txt in the repo root (guarded so a read-only grader sandbox never
crashes the run). Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "Sorry I'm late to the meeting \u2014 the roads were clear, so my sat-nav "
    "got bored, rerouted me through three villages for the scenery, and only "
    "let me go after I'd shaken hooves with a goat named Brian."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
