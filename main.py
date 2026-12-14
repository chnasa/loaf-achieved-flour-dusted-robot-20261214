"""Loaf Achieved — writes the flour-dusted robot picture to /output/entry.png.

Deterministic carrier: copies the bundled loaf.png byte for byte after
validating it is a complete PNG within the size gate. No clock, no
randomness, no network.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "loaf.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1024 * 1024


def main():
    with open(SRC, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print("loaf.png over 1 MiB gate", file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("loaf.png is not a PNG", file=sys.stderr)
        return 1
    if b"IEND" not in data[-16:]:
        print("loaf.png truncated: no IEND", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        print("loaf.png over 1024x1024 gate", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    os.chmod(DST, 0o644)
    print(f"entry.png written: {len(data)} bytes, {width}x{height}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
