#!/usr/bin/env python3
"""Render cover-taste layouts from original video frames."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from statistics import median
import subprocess

from PIL import Image, ImageDraw, ImageFont

SIZES = {"4x3": (1600, 1200), "3x4": (1200, 1600), "16x9": (1920, 1080)}
IVORY = (254, 253, 250)
FONT_DIR = Path.home() / "Library" / "Fonts"


def extract_frame(video, time):
    result = subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-ss", str(time), "-i", str(video), "-map", "0:v:0",
            "-frames:v", "1", "-c:v", "png", "-f", "image2pipe", "pipe:1",
        ],
        capture_output=True,
        check=True,
    )
    if not result.stdout:
        raise ValueError(f"No video frame at {time} seconds")
    with Image.open(BytesIO(result.stdout)) as frame:
        return frame.convert("RGB")


def crop_frame(frame, box):
    left, top, right, bottom = box
    if not (0 <= left < right <= frame.width and 0 <= top < bottom <= frame.height):
        raise ValueError(f"Crop {box} is outside the source frame {frame.size}")
    return frame.crop(box)


def sample_accent(frame, box):
    sample = crop_frame(frame, box)
    sample.thumbnail((100, 100))
    return tuple(round(0.34 * median(channel) + 0.66 * 255)
                 for channel in zip(*sample.getdata()))


def render(frame, layout, size, shade, accent, fonts):
    width, height = size
    shot = crop_frame(frame, layout["crop"])
    shot_height = round(shot.height * width / shot.width)
    shot = shot.resize((width, shot_height), Image.Resampling.LANCZOS)
    fade_start, fade_end = layout["fade"]
    offset = height - shot_height
    if not max(0, offset) <= fade_start < fade_end <= height:
        raise ValueError("Fade must start at or below the top edge of the placed frame")

    image = Image.new("RGB", size, tuple(shade))
    image.paste(shot, (0, offset))
    alpha = []
    for y in range(height):
        t = min(1, max(0, (y - fade_start) / (fade_end - fade_start)))
        alpha.append(round(255 * (1 - t * t * (3 - 2 * t))))
    mask = Image.new("L", (1, height))
    mask.putdata(alpha)
    image.paste(tuple(shade), (0, 0, width, height), mask.resize(size))

    draw = ImageDraw.Draw(image)
    previous_bottom = 0
    for line in layout["lines"]:
        font = ImageFont.truetype(str(fonts[line.get("weight", "heavy")]), line["size"])
        parts = [(part, IVORY) if isinstance(part, str) else (part["accent"], accent)
                 for part in line["parts"]]
        bounds = [draw.textbbox((0, 0), word, font=font, anchor="ls") for word, _ in parts]
        lengths = [draw.textlength(word, font=font) for word, _ in parts]
        x = (width - sum(lengths)) / 2
        y = line["y"]
        baseline = y - min(box[1] for box in bounds)
        bottom = baseline + max(box[3] for box in bounds)
        if x < width * .035 or y < previous_bottom or bottom > fade_end:
            raise ValueError("A title line exceeds the safe margins, overlaps, or extends beyond the fade")
        for (word, color), length in zip(parts, lengths):
            draw.text((x, baseline), word, font=font, anchor="ls", fill=tuple(color))
            x += length
        previous_bottom = bottom
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("layout", type=Path, help="JSON layout with confirmed title")
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--bold-font", type=Path, default=FONT_DIR / "思源黑体 Bold.otf")
    parser.add_argument("--heavy-font", type=Path, default=FONT_DIR / "思源黑体 Heavy.otf")
    args = parser.parse_args()

    try:
        spec = json.loads(args.layout.read_text(encoding="utf-8"))
        layouts = spec["layouts"]
        if not layouts or layouts.keys() - SIZES.keys():
            raise ValueError("Specify at least one known ratio: 4x3, 3x4, 16x9")
        out_dir = args.out_dir or args.video.parent
        output_paths = {ratio: out_dir / f"{args.video.stem}_原片截帧封面_{ratio}.png"
                        for ratio in layouts}
        existing = [str(path) for path in output_paths.values() if path.exists()]
        if existing:
            raise ValueError(f"Output already exists. Use another output directory: {', '.join(existing)}")

        shade = spec.get("shade", (31, 29, 40))
        fonts = {"bold": args.bold_font, "heavy": args.heavy_font}
        frames = {time: extract_frame(args.video, time)
                  for time in dict.fromkeys(layout["time"] for layout in layouts.values())}
        accent = spec.get("accent", IVORY)
        if "accent_sample" in spec:
            accent = sample_accent(next(iter(frames.values())), spec["accent_sample"])

        images = {}
        for ratio, layout in layouts.items():
            frame = frames[layout["time"]]
            color = accent
            if "accent_sample" in layout:
                color = sample_accent(frame, layout["accent_sample"])
            images[ratio] = render(frame, layout, SIZES[ratio], shade, color, fonts)

        out_dir.mkdir(parents=True, exist_ok=True)
        for ratio, image in images.items():
            with output_paths[ratio].open("xb") as output:
                image.save(output, format="PNG")
            print(output_paths[ratio])
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"FFmpeg: {error.stderr.decode(errors='replace')}")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
