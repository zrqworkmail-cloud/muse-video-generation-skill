import json
from pathlib import Path
import subprocess
import sys
import unittest


CLI = Path(__file__).resolve().parents[1] / 'scripts' / 'check_cuts.py'


class CutTests(unittest.TestCase):
    def run_cli(self, args, expected=0):
        result = subprocess.run([sys.executable, '-B', str(CLI), *args.split()],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return json.loads(result.stdout) if result.stdout else None

    def test_overlap(self):
        out = self.run_cli("--fps 24 --frames 48 72 --overlaps 12 --target-frames 108")
        self.assertEqual(out["duration_seconds"], "9/2")
        self.assertEqual(out["joins"][0]["inspect_zero_based"], [35, 36, 42, 47, 48])

    def test_no_implicit_overlap(self):
        out = self.run_cli("--fps 24000/1001 --frames 10 14")
        self.assertEqual(out["duration_seconds"], "1001/1000")
        self.assertEqual(out["joins"][0]["inspect_zero_based"], [9, 10])
        self.assertIsNone(out["delta_frames"])

    def test_baseline_six_clips_do_not_fill_sixty_seconds_with_fades(self):
        out = self.run_cli("--fps 24 --frames 240 240 240 240 240 240 "
                           "--overlaps 12 12 12 12 12 --target-frames 1440", expected=1)
        self.assertEqual(out["delta_frames"], -60)
        self.assertEqual(out["total_frames"], 1380)

    def test_invalid_numbers_and_overlaps(self):
        for args in ("--fps 0 --frames 10", "--fps 1/0 --frames 10", "--fps 30 --frames 0",
                     "--fps 24 --frames 10 8 --overlaps 8", "--fps 24 --frames 10 8 --overlaps -1",
                     "--fps 24 --frames 10 8 10 --overlaps 5 4",
                     "--fps 24 --frames 10 8 10 --overlaps 1"):
            with self.subTest(args=args):
                self.run_cli(args, expected=2)


if __name__ == "__main__":
    unittest.main()
