#!/usr/bin/env python3
"""Inspect actual GIF frames from gallery --motion (requires Pillow)."""
import sys
from pathlib import Path
from PIL import Image

root = Path(sys.argv[1] if len(sys.argv) > 1 else 'target/film')


def rails(gif):
    """The middle line of each of the three markers: solid blocks of the accent, 24 pt high, that stand above one another in the first frame."""
    gif.seek(0)
    pixels = gif.convert('L')
    found, run = [], 0
    for y in range(120, pixels.height):
        ink = sum(1 for x in range(140, 560) if pixels.getpixel((x, y)) < 90)
        run = run + 1 if 18 <= ink <= 28 else 0
        if run == 16:
            found.append(y - 6)
            if len(found) == 3:
                return found
    raise AssertionError(f'{len(found)} markers instead of 3')


def marker_positions(gif, frame, lines):
    gif.seek(frame)
    pixels = gif.convert('L')
    positions = []
    for y in lines:
        ink = [x for x in range(140, 560) if pixels.getpixel((x, y)) < 90]
        assert 18 <= len(ink) <= 28, (frame, y, len(ink))
        positions.append(sum(ink) / len(ink))
    return positions


for name in ('springs', 'reduced', 'hover', 'dialog', 'reveal', 'cards', 'choices', 'board', 'chat', 'colors', 'calendar'):
    with Image.open(root / (name + '.gif')) as gif:
        assert gif.n_frames == 48, (name, gif.n_frames)
        with Image.open(root / (name + '.png')) as sheet:
            sheet.verify()
        if name in ('springs', 'reduced'):
            lines = rails(gif)
            start = marker_positions(gif, 0, lines)
            mid = marker_positions(gif, 4, lines)
            end = marker_positions(gif, 12, lines)
            # The free length of a track in this window is a little over 300 pt; every marker travels all of it.
            assert min(end) - max(start) > 300, (start, end)
            if name == 'springs':
                assert mid[0] > mid[1] > mid[2] > max(start) and max(mid) < min(end)
            else:
                assert mid == end == marker_positions(gif, 3, lines)
            print(name, 'marker centers at the start, 160 ms and the end:', start, mid, end)
        gif.seek(0)
        for i in range(gif.n_frames):
            gif.seek(i)
            gif.load()
        print(name, gif.size, gif.n_frames, 'decoded frames')
