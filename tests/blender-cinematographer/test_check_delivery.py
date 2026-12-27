import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[2]/'skills/blender-cinematographer/scripts/check_delivery.py'


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg and FFprobe required')
class Delivery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.movie = Path(tmp.name)/'step test.mp4'
        # A constant left side. The right side goes white on the fifth frame.
        pixels = b''.join(bytes(8) + bytes([value])*8 for value in [0]*4+[255]*4 for _ in range(16))
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray',
                        '-s', '16x16', '-r', '24000/1001', '-i', '-',
                        '-c:v', 'mpeg4', '-q:v', '1', str(cls.movie)],
                       input=pixels, timeout=30, check=True)

    def invoke(self, *options, size='16x16', count=8, rate='24000/1001', expected=0, path=None):
        result = subprocess.run([sys.executable, str(SCRIPT), str(path or self.movie),
            '--size', size, '--fps', rate, '--frames', str(count), *options],
            capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['passed'], expected == 0)
        return data

    def test_exact_rate_and_pixel_change(self):
        result = self.invoke()
        self.assertEqual(result['decoded_frames'], 8)
        self.assertAlmostEqual(result['seconds'], 8*1001/24000)
        self.assertEqual(result['inspect']['largest_changes'][0]['frame'], 5)

    def test_region_and_interval_preserve_movie_time(self):
        detail = self.invoke('--region','8,0,8,16','--interval','3-7')['inspect']
        self.assertEqual(detail['near_black'], [[3,4]])
        self.assertEqual(detail['near_white'], [[5,7]])
        self.assertEqual(detail['largest_changes'][0]['frame'], 5)

    def test_hold_is_a_review_cue(self):
        detail = self.invoke('--region','0,0,8,16')['inspect']
        self.assertEqual(detail['low_motion'], [[1,8]])
        self.assertEqual(detail['largest_changes'], [])

    def test_wrong_size(self):
        self.assertIn('32x16', str(self.invoke(size='32x16', expected=2)['errors']))

    def test_wrong_length(self):
        self.assertIn('decoded 8', str(self.invoke(count=9, expected=2)['errors']))

    def test_wrong_rate(self):
        self.assertIn('presentation time', str(self.invoke(rate='30', expected=2)['errors']))

    def test_out_of_bounds(self):
        self.invoke('--region','12,0,6,16',expected=1)
        self.invoke('--interval','7-10',expected=1)

    def test_missing_input(self):
        self.invoke(path=self.movie.with_suffix('.absent'), expected=1)
