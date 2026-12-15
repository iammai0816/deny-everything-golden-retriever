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
    try:
        size = os.path.getsize(SRC)
    except OSError as exc:
        print(f"entry.png missing or unreadable: {exc}", file=sys.stderr); return 1
    if size == 0:
        print("entry.png is empty", file=sys.stderr); return 1
    if size > 1048576:
        print(f"entry.png too large: {size} bytes (max 1048576)", file=sys.stderr); return 1
    with open(SRC, "rb") as fh:
        header = fh.read(33)
        # Also verify the IEND trailer so a truncated PNG is rejected.
        fh.seek(max(0, size - 12))
        trailer = fh.read(12)
    if len(header) < 33 or not header.startswith(b"\x89PNG\r\n\x1a\n") or header[12:16] != b"IHDR":
        print("entry.png is not a valid PNG (bad signature or IHDR)", file=sys.stderr); return 1
    if b"IEND" not in trailer:
        print("entry.png is truncated (missing IEND chunk)", file=sys.stderr); return 1
    w, h = struct.unpack(">II", header[16:24])
    if w == 0 or h == 0 or w > 1024 or h > 1024:
        print(f"entry.png dimensions out of bounds: {w}x{h} (max 1024x1024)", file=sys.stderr); return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({w}x{h}, {size} bytes)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
