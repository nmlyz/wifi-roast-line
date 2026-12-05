#!/usr/bin/env python3
"""Write one Wi-Fi roast line to /output/entry.txt.

The entry is a single line roasting the Wi-Fi network and the way it
keeps betraying its owner: the router's favourite hobby is freezing
the owner's face mid-sneeze on a video call and letting forty
colleagues study it for nine seconds. The line is assembled from its
story beats so each beat stays visible in the source, then checked
against the competition rules (1-180 characters, not only white
space) before anything is written.

Standard library only, no network. Deterministic: every run writes
the same bytes, with no trailing newline.
"""

import os
import sys

# Story beats, in order. Beats 1-3 set the scene (the router, the
# hobby, the victim); beats 4-6 are the betrayal itself (frozen
# mid-sneeze, on Zoom, in front of forty colleagues); beat 7 is the
# turn that closes the line (nine seconds of being studied).
BEATS = (
    "The router's favourite hobby is ",  # the router, personified
    "freezing my face mid-sneeze ",      # the betrayal, mid-action
    "on Zoom ",                          # where it happens
    "and letting forty colleagues ",     # the audience
    "study it for nine seconds.",        # the turn: being studied
)

MAX_LENGTH = 180
MIN_LENGTH = 1
ENTRY_NAME = "entry.txt"


def build_entry(beats):
    """Join the story beats into the single roast line."""
    return "".join(beats)


def check_entry(entry):
    """Verify the entry against the competition rules.

    Returns a list of rule violations; empty means the entry is valid.
    """
    problems = []
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        problems.append("length must be %d-%d characters, got %d"
                        % (MIN_LENGTH, MAX_LENGTH, len(entry)))
    if not entry.strip():
        problems.append("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        problems.append("entry must be a single line")
    if entry != entry.strip():
        problems.append("leading or trailing whitespace is not allowed")
    return problems


def write_entry(entry, out_dir):
    """Write the entry bytes to <out_dir>/entry.txt, mode 0644.

    Reads the file back afterwards and refuses to report success
    unless the bytes on disk are exactly the entry bytes.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_NAME)
    data = entry.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise IOError("entry.txt on disk does not match the entry")
    return path


def main():
    entry = build_entry(BEATS)
    problems = check_entry(entry)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(entry, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
