"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Writes one editorial cartoon to /output/entry.png: a golden retriever
sitting proudly in the crater of an exploded teal sofa cushion, white
stuffing fluff piled around it like a throne, one paw raised in a solemn
oath of denial, side-eye and smirk doing the storytelling. The cartoon
itself (cartoon.png, generated and iterated in the build session) ships
beside this program; running the program copies it byte-for-byte to the
output path, so every run is deterministic.
"""

import os
import sys

MAX_BYTES = 1_048_576  # the gate: at most 1 MiB, at most 1024x1024

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cartoon.png")
DEFAULT_OUTPUT = "/output/entry.png"


def main(argv):
    output = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(SOURCE, "rb") as src:
        data = src.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("cartoon.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"cartoon.png is {len(data)} bytes, over the 1 MiB gate")
    with open(output, "wb") as dst:
        dst.write(data)
    print(f"wrote {output} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
