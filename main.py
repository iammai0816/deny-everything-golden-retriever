"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Writes the editorial cartoon (entry.png, drawn in the build session:
a golden retriever sitting proudly in an exploded teal sofa cushion,
fluff toupee on its head, denying everything) to the output directory
for the judge. Standard library only; deterministic.
"""
import os, shutil, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

def main() -> int:
    with open(SRC, "rb") as fh:
        header = fh.read(33)
    if not header.startswith(b"\x89PNG\r\n\x1a\n") or header[12:16] != b"IHDR":
        print("entry.png is not a PNG", file=sys.stderr); return 1
    w, h = struct.unpack(">II", header[16:24])
    if w > 1024 or h > 1024 or os.path.getsize(SRC) > 1048576:
        print(f"entry.png out of bounds: {w}x{h}", file=sys.stderr); return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out, "entry.png"))
    print(f"wrote {out}/entry.png ({w}x{h})")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
