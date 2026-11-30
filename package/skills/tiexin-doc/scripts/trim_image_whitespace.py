#!/usr/bin/env python3
"""Trim transparent and near-white outer margins from an 8-bit PNG."""

from __future__ import annotations

import argparse
import binascii
import json
import struct
import sys
import zlib
from pathlib import Path
from typing import List, Sequence, Tuple


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
RGBA = Tuple[int, int, int, int]


def fail(message: str) -> "NoReturn":
    raise ValueError(message)


def unfilter_rows(payload: bytes, width: int, height: int, bytes_per_pixel: int) -> List[bytearray]:
    row_size = width * bytes_per_pixel
    expected = height * (row_size + 1)
    if len(payload) != expected:
        fail(f"invalid PNG scanline length: expected {expected}, got {len(payload)}")

    rows: List[bytearray] = []
    offset = 0
    previous = bytearray(row_size)
    for _ in range(height):
        filter_type = payload[offset]
        offset += 1
        encoded = payload[offset : offset + row_size]
        offset += row_size
        row = bytearray(row_size)
        for index, value in enumerate(encoded):
            left = row[index - bytes_per_pixel] if index >= bytes_per_pixel else 0
            up = previous[index]
            upper_left = previous[index - bytes_per_pixel] if index >= bytes_per_pixel else 0
            if filter_type == 0:
                prediction = 0
            elif filter_type == 1:
                prediction = left
            elif filter_type == 2:
                prediction = up
            elif filter_type == 3:
                prediction = (left + up) // 2
            elif filter_type == 4:
                estimate = left + up - upper_left
                distances = (abs(estimate - left), abs(estimate - up), abs(estimate - upper_left))
                prediction = (left, up, upper_left)[distances.index(min(distances))]
            else:
                fail(f"unsupported PNG filter type: {filter_type}")
            row[index] = (value + prediction) & 0xFF
        rows.append(row)
        previous = row
    return rows


def read_png(path: Path) -> Tuple[int, int, List[List[RGBA]]]:
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        fail(f"not a PNG file: {path}")

    offset = len(PNG_SIGNATURE)
    width = height = bit_depth = color_type = interlace = None
    idat = bytearray()
    while offset < len(data):
        if offset + 12 > len(data):
            fail("truncated PNG chunk")
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        kind = data[offset + 4 : offset + 8]
        chunk_start = offset + 8
        chunk_end = chunk_start + length
        if chunk_end + 4 > len(data):
            fail("truncated PNG chunk payload")
        chunk = data[chunk_start:chunk_end]
        expected_crc = struct.unpack(">I", data[chunk_end : chunk_end + 4])[0]
        actual_crc = binascii.crc32(kind + chunk) & 0xFFFFFFFF
        if expected_crc != actual_crc:
            fail(f"PNG CRC mismatch in {kind.decode('ascii', 'replace')}")
        if kind == b"IHDR":
            if len(chunk) != 13:
                fail("invalid PNG IHDR")
            width, height, bit_depth, color_type, _, _, interlace = struct.unpack(">IIBBBBB", chunk)
        elif kind == b"IDAT":
            idat.extend(chunk)
        elif kind == b"IEND":
            break
        offset = chunk_end + 4

    if width is None or height is None or bit_depth is None or color_type is None or interlace is None:
        fail("PNG is missing IHDR")
    if bit_depth != 8 or interlace != 0 or color_type not in (0, 2, 4, 6):
        fail("only non-interlaced 8-bit grayscale, RGB, grayscale-alpha, or RGBA PNGs are supported")

    channels = {0: 1, 2: 3, 4: 2, 6: 4}[color_type]
    rows = unfilter_rows(zlib.decompress(bytes(idat)), width, height, channels)
    pixels: List[List[RGBA]] = []
    for row in rows:
        converted: List[RGBA] = []
        for index in range(width):
            start = index * channels
            if color_type == 0:
                gray = row[start]
                converted.append((gray, gray, gray, 255))
            elif color_type == 2:
                converted.append((row[start], row[start + 1], row[start + 2], 255))
            elif color_type == 4:
                gray, alpha = row[start], row[start + 1]
                converted.append((gray, gray, gray, alpha))
            else:
                converted.append((row[start], row[start + 1], row[start + 2], row[start + 3]))
        pixels.append(converted)
    return width, height, pixels


def is_content(pixel: RGBA, white_threshold: int, alpha_threshold: int) -> bool:
    red, green, blue, alpha = pixel
    if alpha <= alpha_threshold:
        return False
    return not (red >= white_threshold and green >= white_threshold and blue >= white_threshold)


def crop_pixels(
    pixels: Sequence[Sequence[RGBA]],
    padding: int,
    white_threshold: int,
    alpha_threshold: int,
) -> Tuple[List[List[RGBA]], Tuple[int, int, int, int]]:
    height = len(pixels)
    width = len(pixels[0]) if height else 0
    points = [
        (x, y)
        for y, row in enumerate(pixels)
        for x, pixel in enumerate(row)
        if is_content(pixel, white_threshold, alpha_threshold)
    ]
    if not points:
        fail("image contains no non-transparent or non-white content")
    left = max(0, min(x for x, _ in points) - padding)
    top = max(0, min(y for _, y in points) - padding)
    right = min(width, max(x for x, _ in points) + padding + 1)
    bottom = min(height, max(y for _, y in points) + padding + 1)
    cropped = [list(row[left:right]) for row in pixels[top:bottom]]
    return cropped, (left, top, right, bottom)


def png_chunk(kind: bytes, payload: bytes) -> bytes:
    checksum = binascii.crc32(kind + payload) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", checksum)


def write_png(path: Path, pixels: Sequence[Sequence[RGBA]]) -> None:
    height = len(pixels)
    width = len(pixels[0]) if height else 0
    if not width or not height:
        fail("cropped image has zero dimensions")
    scanlines = bytearray()
    for row in pixels:
        scanlines.append(0)
        for red, green, blue, alpha in row:
            scanlines.extend((red, green, blue, alpha))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    output = PNG_SIGNATURE + png_chunk(b"IHDR", ihdr) + png_chunk(b"IDAT", zlib.compress(bytes(scanlines), 9)) + png_chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--padding", type=int, default=24, help="content padding in pixels (default: 24)")
    parser.add_argument("--white-threshold", type=int, default=250, help="RGB values at or above this are background (default: 250)")
    parser.add_argument("--alpha-threshold", type=int, default=8, help="alpha values at or below this are background (default: 8)")
    parser.add_argument("--format", choices=("json", "pretty"), default="json")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.padding < 0 or not 0 <= args.white_threshold <= 255 or not 0 <= args.alpha_threshold <= 255:
        raise SystemExit("padding must be >= 0; thresholds must be between 0 and 255")
    if args.input.resolve() == args.output.resolve():
        raise SystemExit("input and output must be different paths")
    try:
        input_width, input_height, pixels = read_png(args.input)
        cropped, box = crop_pixels(pixels, args.padding, args.white_threshold, args.alpha_threshold)
        write_png(args.output, cropped)
    except (OSError, ValueError, zlib.error) as exc:
        print(f"trim_image_whitespace: {exc}", file=sys.stderr)
        return 2

    output_height = len(cropped)
    output_width = len(cropped[0])
    result = {
        "input": str(args.input),
        "output": str(args.output),
        "inputWidth": input_width,
        "inputHeight": input_height,
        "outputWidth": output_width,
        "outputHeight": output_height,
        "contentBoxWithPadding": {"left": box[0], "top": box[1], "right": box[2], "bottom": box[3]},
        "trimmed": (input_width, input_height) != (output_width, output_height),
        "padding": args.padding,
        "whiteThreshold": args.white_threshold,
        "alphaThreshold": args.alpha_threshold,
    }
    if args.format == "pretty":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
