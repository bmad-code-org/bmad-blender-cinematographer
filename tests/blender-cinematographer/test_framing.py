import json
from pathlib import Path
import shutil
import subprocess
import unittest

SCRIPT = Path(__file__).resolve().parents[2]/'skills/blender-cinematographer/scripts/framing.py'


@unittest.skipUnless(shutil.which('blender'), 'Blender required')
class Projection(unittest.TestCase):
    def run_case(self, *args, setup="pass"):
        result = subprocess.run(['blender', '-b', '--factory-startup', '--disable-autoexec',
            '--python-exit-code','1','--python-expr',setup,'--python',str(SCRIPT),'--',*args],
            capture_output=True, text=True, timeout=60)
        row = next(json.loads(x) for x in result.stdout.splitlines() if x.startswith('{'))
        self.assertEqual(result.returncode == 0, row['passed'])
        return row

    def test_visible(self):
        self.assertTrue(self.run_case('Cube','1','2')['passed'])

    def test_small(self):
        self.assertFalse(self.run_case('Cube','1','2','--pixels','3000')['passed'])

    def test_missing(self):
        self.assertIn('error', self.run_case('Unknown','1','2'))

    def test_leaves_and_returns_between_endpoints(self):
        setup = """import bpy
cube = bpy.data.objects['Cube']
for f, x in [(1, 0), (2, 7), (3, 0)]:
    cube.location.x = x
    cube.keyframe_insert(data_path='location', frame=f)
"""
        row = self.run_case('Cube', '1', '3', setup=setup)
        self.assertFalse(row['passed'])
        self.assertEqual(row['margin_frame'], 2)
        self.assertLess(row['margin'], 0)
