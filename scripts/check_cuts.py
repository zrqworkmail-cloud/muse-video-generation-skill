"""Count frames and suggest cut inspection points for conformed, trimmed clips."""
import argparse
import json
from fractions import Fraction


def calculate(frames, overlaps, fps, target):
    if fps <= 0 or not frames or min(frames) <= 0 or (target is not None and target <= 0):
        raise ValueError("FPS, clip lengths and target must be positive")
    if overlaps is None:
        overlaps = [0] * (len(frames) - 1)
    if len(overlaps) != len(frames) - 1:
        raise ValueError("provide one overlap per join, including 0 for hard cuts")
    for i, n in enumerate(overlaps):
        if not 0 <= n < min(frames[i], frames[i + 1]):
            raise ValueError(f"join {i + 1}: overlap must be shorter than both clips")
        if i and overlaps[i - 1] + n > frames[i]:
            raise ValueError(f"clip {i + 1}: three-way overlap needs a separate timeline")
    total = sum(frames) - sum(overlaps)
    cuts = []
    end = frames[0]
    for i, n in enumerate(overlaps):
        start = end - n
        samples = {start - 1, end}
        if n:
            samples.update((start, start + n // 2, end - 1))
        cuts.append({"after_clip": i + 1, "overlap_frames": n,
                     "inspect_zero_based": sorted(samples)})
        end = start + frames[i + 1]
    return {"fps": str(fps), "total_frames": total,
            "duration_seconds": str(Fraction(total) / fps),
            "delta_frames": None if target is None else total - target, "joins": cuts}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fps", required=True)
    p.add_argument("--frames", type=int, nargs="+", required=True)
    p.add_argument("--overlaps", type=int, nargs="+")
    p.add_argument("--target-frames", type=int)
    args = p.parse_args()
    try:
        result = calculate(args.frames, args.overlaps, Fraction(args.fps), args.target_frames)
    except (ValueError, ZeroDivisionError) as error:
        p.error(str(error))
    print(json.dumps(result, indent=2))
    return int(result["delta_frames"] not in (None, 0))


if __name__ == "__main__":
    raise SystemExit(main())
