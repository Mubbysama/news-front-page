"""Deliver the front page to the harness output folder.

The repository holds one picture, entry.png: a newspaper front page
summing up Tuesday 24 November 2026. This program copies it unchanged
to $MAKEFUN_OUTPUT_DIR/entry.png.
"""

import hashlib
import os
import sys
from pathlib import Path

PICTURE = "entry.png"
LIMIT = 1_048_576


def kind_of(blob):
    """Name the picture format from its first bytes, or None."""
    if blob[:3] == b"\xff\xd8\xff":
        return "JPEG"
    if blob[:8] == b"\x89PNG\r\n\x1a\n":
        return "PNG"
    return None


def load_picture():
    """Read the bundled front page and check it is a real picture."""
    path = Path(__file__).resolve().parent / PICTURE
    if not path.is_file():
        print(f"front page not found beside this program: {path}", file=sys.stderr)
        raise SystemExit(1)
    blob = path.read_bytes()
    kind = kind_of(blob)
    if kind is None:
        print("entry.png is neither a JPEG nor a PNG picture", file=sys.stderr)
        raise SystemExit(1)
    if len(blob) > LIMIT:
        print("entry.png is larger than the 1 MiB limit", file=sys.stderr)
        raise SystemExit(1)
    print(f"bundled {kind} picture: {len(blob)} bytes")
    return blob


def write_out(blob):
    """Write the picture to the output folder and check the copy."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / PICTURE
    target.write_bytes(blob)
    written = target.read_bytes()
    if len(written) != len(blob):
        print("the copy is a different size from the bundled picture", file=sys.stderr)
        raise SystemExit(1)
    digest = hashlib.sha256(written).hexdigest()
    if digest != hashlib.sha256(blob).hexdigest():
        print("the copy does not match the bundled picture", file=sys.stderr)
        raise SystemExit(1)
    print(f"wrote {target} ({len(blob)} bytes, sha256 {digest[:12]}...)")


def main():
    write_out(load_picture())


if __name__ == "__main__":
    main()
