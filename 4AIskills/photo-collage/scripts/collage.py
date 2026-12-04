#!/usr/bin/env python3
"""Compose screenshots at native size and verify the saved PNG's tile pixels."""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageColor


def nonnegative(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be zero or greater")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=Path, help="inputs in reading order")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--layout", choices=("vertical", "horizontal", "grid"), default="vertical")
    parser.add_argument("--columns", type=int, default=2, help="columns for grid layout")
    parser.add_argument("--gap", type=nonnegative, default=0)
    parser.add_argument("--divider", type=nonnegative, default=2, help="divider thickness in pixels; 0 disables")
    parser.add_argument("--divider-color", default="#777777")
    parser.add_argument("--margin", type=nonnegative, default=0)
    parser.add_argument("--background", default="black", help="Pillow color or transparent")
    args = parser.parse_args()
    if args.columns < 1:
        parser.error("--columns must be at least 1")
    if args.output.suffix.lower() != ".png":
        parser.error("--output must end in .png")
    if args.output.exists() or args.output.resolve() in [p.resolve() for p in args.images]:
        parser.error("output must be a new file, distinct from all inputs")
    background = (0, 0, 0, 0) if args.background == "transparent" else ImageColor.getcolor(args.background, "RGBA")
    images = []
    for path in args.images:
        with Image.open(path) as source:
            images.append(source.convert("RGBA"))

    columns = {"vertical": 1, "horizontal": len(images), "grid": min(args.columns, len(images))}[args.layout]
    rows = [images[i:i + columns] for i in range(0, len(images), columns)]
    widths = [max(row[col].width for row in rows if col < len(row)) for col in range(columns)]
    heights = [max(img.height for img in row) for row in rows]
    separation = args.gap + args.divider
    size = (sum(widths) + separation * (columns - 1) + 2 * args.margin,
            sum(heights) + separation * (len(rows) - 1) + 2 * args.margin)
    canvas = Image.new("RGBA", size, background)
    divider_boxes = []
    if args.divider:
        color = ImageColor.getcolor(args.divider_color, "RGBA")
        edge = args.margin
        for width in widths[:-1]:
            edge += width
            start = edge + args.gap // 2
            divider_boxes.append((start, args.margin, start + args.divider, size[1] - args.margin))
            edge += separation
        edge = args.margin
        for height in heights[:-1]:
            edge += height
            start = edge + args.gap // 2
            divider_boxes.append((args.margin, start, size[0] - args.margin, start + args.divider))
            edge += separation
        for box in divider_boxes:
            canvas.paste(color, box)
    placements = []
    y = args.margin
    for row, height in zip(rows, heights):
        x = args.margin
        for col, img in enumerate(row):
            # No mask: copy RGBA pixels exactly, including source transparency.
            canvas.paste(img, (x, y))
            placements.append((x, y, img.width, img.height))
            x += widths[col] + separation
        y += height + separation

    args.output.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation also protects existing outputs from races.
    with args.output.open("xb") as output:
        canvas.save(output, format="PNG")
    with Image.open(args.output) as saved:
        actual = saved.convert("RGBA")
        if actual.size != size:
            raise RuntimeError("Saved canvas dimensions differ")
        for box in divider_boxes:
            region = actual.crop(box)
            if region.tobytes() != Image.new("RGBA", region.size, color).tobytes():
                raise RuntimeError("Divider verification failed")
        for path, source, (x, y, width, height) in zip(args.images, images, placements):
            if actual.crop((x, y, x + width, y + height)).tobytes() != source.tobytes():
                raise RuntimeError(f"Pixel verification failed: {path}")
    print(json.dumps({"output": str(args.output.resolve()), "size": size,
                      "layout": args.layout, "verified": True,
                      "tiles": [{"source": str(p.resolve()), "box": box}
                                for p, box in zip(args.images, placements)]}, indent=2))


if __name__ == "__main__":
    main()
