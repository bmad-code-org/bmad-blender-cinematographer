# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Verify a local constant-rate movie and locate frames for human inspection."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import subprocess
import sys


def parse_tuple(value, separator, count):
    numbers = tuple(int(v) for v in value.split(separator))
    if len(numbers) != count:
        raise ValueError(f"Expected {count} integers separated by {separator}")
    return numbers


def inspect_timing(path, size, fps, count):
    probe = subprocess.run([
        'ffprobe', '-v', 'error', '-select_streams', 'v:0',
        '-show_entries', 'stream=time_base,duration_ts:frame=width,height,best_effort_timestamp,duration,pkt_duration',
        '-of', 'json', str(path)
    ], capture_output=True, text=True)
    if probe.returncode or probe.stderr.strip():
        raise ValueError(probe.stderr.strip()[:500] or 'FFprobe failed')
    data = json.loads(probe.stdout)
    frames = data.get('frames', [])
    if not frames:
        raise ValueError('No decoded video frames')
    stream = data['streams'][0]
    tick = Fraction(stream['time_base'])
    timestamps = [int(f['best_effort_timestamp']) for f in frames]
    times = [(t - timestamps[0]) * tick for t in timestamps]
    problems = []
    if len(frames) != count:
        problems.append(f'Expected {count} frames, decoded {len(frames)}')
    sizes = sorted({(f['width'], f['height']) for f in frames})
    if sizes != [size]:
        problems.append(f'Expected {size[0]}x{size[1]}, observed {sizes}')
    if tick <= 0:
        raise ValueError('Invalid stream time base')
    tolerance = tick if tick < 1 / fps else Fraction(0)
    for index, stamp in enumerate(times):
        if (index and stamp <= times[index-1]) or abs(stamp - index / fps) > tolerance:
            problems.append(f'Unexpected presentation time at movie frame {index+1}')
            break
    tail = frames[-1].get('duration') or frames[-1].get('pkt_duration')
    if tail and int(tail) > 0:
        duration = times[-1] + int(tail) * tick
    elif stream.get('duration_ts') is not None:
        duration = int(stream['duration_ts']) * tick
    else:
        raise ValueError('Last frame duration unavailable')
    if abs(duration - count / fps) > tolerance:
        problems.append(f'Expected {float(count/fps):.6f} seconds, observed {float(duration):.6f}')
    return dict(decoded_frames=len(frames), sizes=sizes, seconds=float(duration), errors=problems)


def ranges(indices):
    result = []
    for i in indices:
        if result and i == result[-1][1]+1:
            result[-1][1] = i
        else:
            result.append([i, i])
    return result


def inspect_pixels(path, region, fps, interval):
    first, last = interval
    filters = []
    filters.append(f'trim=start_frame={first-1}:end_frame={last}')
    if region:
        x, y, w, h = region
        filters.append(f'crop={w}:{h}:{x}:{y}:exact=1')
    filters.extend(['scale=96:54:flags=area', 'format=gray'])
    result = subprocess.run([
        'ffmpeg', '-nostdin', '-v', 'error', '-xerror', '-noautorotate', '-i', str(path),
        '-map', '0:v:0', '-vf', ','.join(filters), '-fps_mode', 'passthrough',
        '-f', 'rawvideo', '-pix_fmt', 'gray', 'pipe:1'
    ], capture_output=True)
    if result.returncode or result.stderr.strip():
        raise ValueError(result.stderr.decode(errors='replace')[:500] or 'FFmpeg failed')
    length = 96 * 54
    if len(result.stdout) != (last-first+1) * length:
        raise ValueError('Thumbnail count disagrees with decoded timestamps')
    levels, changes, stills, dark, bright = [], [], [], [], []
    previous = None
    for i in range(first, last+1):
        offset = (i-first)*length
        pixels = result.stdout[offset:offset+length]
        levels.append(sum(pixels)/length)
        if max(pixels) < 10:
            dark.append(i)
        if min(pixels) > 245:
            bright.append(i)
        if previous is not None:
            delta = sum(abs(a-b) for a, b in zip(previous, pixels))/length
            changes.append((delta, i))
            if delta <= .25:
                stills.append(i)
        previous = pixels
    return dict(
        region=region or 'full frame', interval=interval,
        darkest_frame=first+levels.index(min(levels)), brightest_frame=first+levels.index(max(levels)),
        near_black=ranges(dark), near_white=ranges(bright),
        low_motion=[[a-1,b] for a,b in ranges(stills) if b-a+2 >= max(3, math.ceil(fps/3))],
        largest_changes=[dict(frame=i, mean_absolute_delta=round(d, 3),
                              mean_brightness_change=round(levels[i-first]-levels[i-first-1], 3))
                         for d,i in sorted(changes, reverse=True)[:5] if d > .25])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('movie', type=Path)
    parser.add_argument('--size', required=True, help='Expected coded width x height, e.g. 1280x720')
    parser.add_argument('--fps', required=True, help='Frames per second, e.g. 24 or 24000/1001')
    parser.add_argument('--frames', type=int, required=True, help='Expected decoded frame count')
    parser.add_argument('--region', help='Review only this rectangle for pixel changes, e.g. 0,0,320,240')
    parser.add_argument('--interval', help='Restrict pixel review to inclusive movie frames, e.g. 30-52')
    args = parser.parse_args()
    try:
        path = args.movie.resolve(strict=True)
        if not path.is_file():
            raise ValueError('Expected a local movie file')
        fps = Fraction(args.fps)
        size = parse_tuple(args.size, 'x', 2)
        if min(size) <= 0 or fps <= 0 or args.frames <= 0:
            raise ValueError('Size, rate and count must be positive')
        interval = parse_tuple(args.interval, '-', 2) if args.interval else (1, args.frames)
        if not 1 <= interval[0] <= interval[1] <= args.frames:
            raise ValueError('Review interval must lie inside the movie')
        region = parse_tuple(args.region, ',', 4) if args.region else None
        if region:
            x,y,w,h = region
            if min(x,y) < 0 or min(w,h) <= 0 or x+w > size[0] or y+h > size[1]:
                raise ValueError('Review rectangle must fit inside the expected image')
        report = inspect_timing(path, size, fps, args.frames)
        if not report['errors']:
            report['inspect'] = inspect_pixels(path, region, fps, interval)
        report['passed'] = not report['errors']
    except (OSError, ValueError, KeyError, IndexError, ZeroDivisionError, OverflowError) as exc:
        print(json.dumps(dict(passed=False, errors=[f'Check unavailable or invalid input: {exc}'])))
        return 1
    print(json.dumps(report))
    return 0 if report['passed'] else 2


if __name__ == '__main__':
    sys.exit(main())
