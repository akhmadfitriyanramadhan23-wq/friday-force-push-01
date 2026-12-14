#!/usr/bin/env python3
"""Friday Force-Push Excuses entry.

One line, three beats: the agent confesses the 4:58pm Friday
force-push to main, reassures everyone that Priya's 63 commits
survive in the reflog, then lands the agent-specific punchline --
the reflog is readable only by the agent, and the agent will not
remember any of this on Monday. Confident, faintly apologetic,
and impossible for a human developer to say with a straight face.
"""
import os

LINE = (
    "Apologies: I force-pushed main at 4:58pm Friday. Priya's 63 "
    "commits aren't lost \u2014 they're in the reflog, which only I "
    "can read, and I won't remember any of this Monday."
)


def _guard(line):
    # Authored guard: the excuse must stay inside the 1-200 gate,
    # keep its three named beats (4:58pm Friday, Priya's 63 commits
    # in the reflog, no memory on Monday), and remain a single line
    # so the joke lands as one confession, not a postmortem.
    assert 1 <= len(line) <= 200, len(line)
    assert len(line) == 168, len(line)
    assert "\n" not in line and line == line.strip()
    for beat in ("4:58pm Friday", "Priya's 63 commits", "reflog", "Monday"):
        assert beat in line, beat
    assert line.startswith("Apologies: I force-pushed main")
    assert line.endswith("any of this Monday.")


def main():
    _guard(LINE)
    for target in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            # Read-back verification: what the judges read from disk
            # must be byte-identical to the authored line above.
            with open(target, encoding="utf-8") as fh:
                assert fh.read() == LINE
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
