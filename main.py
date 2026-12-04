"""Layang-Layang Bayangan — make.fun entry for "Cerita Pendek Terbaik
untuk Animasi AI" (u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6).

The entry is one complete short story, at most 1000 characters, written in
Indonesian to be turned into an AI animation. The story itself lives in
story.txt, shipped in this repository; this program only reads that file,
checks it against the brief (UTF-8 text, 1 to 1000 characters, not only
whitespace), and writes it byte for byte to /output/entry.txt, the file
the sealed scorer reads.

Run:  python3 main.py [output-path]     (default output: /output/entry.txt)

Deterministic: same input file, same output bytes, every run. No network,
no environment secrets, no files outside this repository.
"""

import os
import sys

STORY_FILE = "story.txt"
DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 1000


def repo_root():
    """Directory holding this file — the repository root."""
    return os.path.dirname(os.path.abspath(__file__))


def load_story(root):
    """Read the shipped story as strict UTF-8 text."""
    path = os.path.join(root, STORY_FILE)
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def validate(story):
    """Enforce the brief: 1 to 1000 characters, not only whitespace."""
    if not isinstance(story, str):
        raise ValueError("story is not text")
    if len(story) < 1 or len(story) > MAX_CHARS:
        raise ValueError(
            "story is %d characters; the brief allows 1 to %d"
            % (len(story), MAX_CHARS)
        )
    if not story.strip():
        raise ValueError("story is only whitespace")
    return story


def write_entry(story, output_path):
    """Write the story byte for byte, creating the output directory."""
    parent = os.path.dirname(os.path.abspath(output_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(story)
    return output_path


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    story = validate(load_story(repo_root()))
    write_entry(story, output_path)
    print("wrote %d characters to %s" % (len(story), output_path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
