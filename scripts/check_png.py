"""Read-only PNG inspection. Requires Pillow."""
import argparse
import re
from PIL import Image

def size_arg(value):
    if not re.fullmatch(r"[1-9][0-9]*[xX][1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("Use WIDTHxHEIGHT, for example 512x512")
    return tuple(map(int, value.lower().split("x")))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--transparent", action="store_true", default=True, help="Transparency is always checked")
    p.add_argument("--square", action="store_true")
    p.add_argument("--size", type=size_arg)
    args = p.parse_args()
    try:
        with Image.open(args.file) as im:
            if im.format != "PNG":
                p.exit(1, "Expected a PNG file.\n")
            w, h = im.size
            a = im.convert("RGBA").getchannel("A")
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        p.exit(1, str(exc) + "\n")
    hist = a.histogram()
    box = a.point(lambda x: 255 if x >= 128 else 0).getbbox()
    print(f"{w}x{h} | clear {hist[0]/(w*h):.2%} | opaque {hist[255]/(w*h):.2%}")
    errors = []
    if not a.getbbox():
        errors.append("Image is empty.")
    if not hist[0]:
        errors.append("No fully transparent pixels.")
    if args.square and w != h:
        errors.append("Expected a square.")
    if args.size and args.size != (w, h):
        errors.append(f"Expected {args.size[0]}x{args.size[1]}.")
    if box:
        l, t, r, b = box
        margins = (l, t, w-r, h-b)
        print("Solid margins L T R B (px)", *margins)
        if min(margins) < .01 * min(w, h):
            print("Warning: inspect near-edge pixels for clipping or debris.")
    elif a.getbbox():
        print("Warning: all visible content is faint.")
    for msg in errors:
        print("FAIL", msg)
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
