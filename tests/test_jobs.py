"""Exercise a real child process using only temporary files and a stand-in sampler."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
import unittest
from unittest.mock import patch

from jobs import Jobs

WORKER = """
import argparse, os, time
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--seeds', type=int, nargs=4)
parser.add_argument('--output', type=Path)
args = parser.parse_args()
assert os.environ['HF_HUB_OFFLINE'] == os.environ['TRANSFORMERS_OFFLINE'] == '1'
assert Path('image-only.safetensors').is_file()
for seed in args.seeds:
    p = args.output / f'{seed:02d}.png'
    p.with_suffix('.json').write_text('{}')
    if seed == 6:
        while not Path('continue').exists():
            time.sleep(0.01)
    if seed == 12:
        raise SystemExit('Private diagnostics')
    p.write_bytes(b'mock')
"""


class TestJobs(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.output = self.root / 'renders'
        python = self.root / '.venv/bin/python'
        python.parent.mkdir(parents=True)
        python.symlink_to(sys.executable)
        weights = self.root / 'weights/klein-base-4b/model_index.json'
        weights.parent.mkdir(parents=True)
        weights.touch()
        (self.root / 'image-only.safetensors').touch()
        worker = self.root / 'fake.py'
        worker.write_text(WORKER)
        self.enterContext(patch('jobs.DRAW', worker))
        self.enterContext(patch('jobs.on_battery', return_value=False))
        self.jobs = Jobs(self.root, self.output)
        self.addCleanup(self.jobs.close)

    def wait_for(self, state, done):
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            status = self.jobs.status()
            if (status['state'], status['done']) == (state, done):
                return status
            time.sleep(0.02)
        self.fail(str(self.jobs.status()))

    def test_progress_lock_and_repeat(self):
        self.jobs.start(5)
        self.wait_for('running', 1)
        other = Jobs(self.root, self.output)
        self.addCleanup(other.close)
        for service in (self.jobs, other):
            with self.assertRaisesRegex(RuntimeError, 'already running'):
                service.start(5)
        (self.root / 'continue').touch()
        self.wait_for('complete', 4)
        self.jobs.start(5)
        self.wait_for('complete', 4)
        self.assertEqual(len(list(self.output.glob('*/05.png'))), 2)

    def test_partial_failure_and_shutdown(self):
        self.jobs.start(9)
        result = self.wait_for('error', 3)
        self.assertNotIn('Private', result['message'])
        self.jobs.start(5)
        self.wait_for('running', 1)
        self.jobs.close()
        self.assertEqual(self.jobs.status()['state'], 'error')

    def test_preflight(self):
        with self.assertRaises(RuntimeError):
            self.jobs.start(-1)
        with patch('jobs.on_battery', return_value=True), self.assertRaisesRegex(RuntimeError, 'power'):
            self.jobs.start(5)
        (self.root / 'image-only.safetensors').unlink()
        self.assertFalse(self.jobs.status()['available'])
        with self.assertRaises(RuntimeError):
            self.jobs.start(5)
        self.assertFalse(self.output.exists())
