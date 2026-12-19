"""Write the entry picture to the grader output directory.

The picture is a 1024x1024 PNG of a tiny flour-dusted kitchen robot
proudly holding a hilariously lopsided sourdough loaf. It ships in this
repository as asset.png; this program copies its bytes into a fresh file
in the output directory so the result is deterministic and readable.
"""

import os
import sys


def output_dir() -> str:
    """Return the grader output directory, with a local fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def asset_path() -> str:
    """Locate asset.png beside this file, wherever the repo is mounted."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "asset.png")


def main() -> int:
    source = asset_path()
    with open(source, "rb") as handle:
        data = handle.read()

    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print("asset.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > 1024 * 1024:
        print("asset.png exceeds 1 MiB", file=sys.stderr)
        return 1
    # PNG IHDR: width and height are big-endian uint32 at bytes 16..24.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        print(f"asset.png is {width}x{height}, expected 1024x1024", file=sys.stderr)
        return 1

    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
