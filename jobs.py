"""Run the local sampler without loading the model into the web process."""
from datetime import datetime
import os
from pathlib import Path
import subprocess
import sys
from tempfile import mkdtemp
from threading import Lock, Thread

DRAW = Path(__file__).resolve().parent / "experiment" / "draw.py"
TOTAL = 4


def on_battery():
    if sys.platform != "darwin":
        return False
    try:
        result = subprocess.run(
            ["/usr/bin/pmset", "-g", "batt"], capture_output=True, timeout=2
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return b"Battery Power" in result.stdout


class Jobs:
    def __init__(self, engine: Path, output: Path):
        self.engine = engine.resolve()
        self.output = output.resolve()
        self.python = self.engine / ".venv/bin/python"
        self.process = None
        self.expected = []
        self.lock = Lock()

    def _status(self):
        available = (
            self.python.is_file()
            and os.access(self.python, os.X_OK)
            and (self.engine / "image-only.safetensors").is_file()
            and (self.engine / "weights/klein-base-4b/model_index.json").is_file()
        )
        # draw.py publishes each PNG atomically after writing its settings.
        result = self.process.poll() if self.process else None
        done = sum(p.is_file() and p.with_suffix(".json").is_file() for p in self.expected)
        if self.process is None:
            state = "idle"
            message = "" if available else "Set up the local model to generate studies."
        elif result is None:
            state, message = "running", f"Rendering {min(done + 1, TOTAL)} of {TOTAL}"
        elif result == 0 and done == TOTAL:
            state, message = "complete", "Four studies saved."
        else:
            state, message = "error", "Rendering stopped. Check the local model and try again."
        return dict(available=available, state=state, done=done, total=TOTAL, message=message)

    def status(self):
        with self.lock:
            return self._status()

    def start(self, first_seed: int):
        with self.lock:
            current = self._status()
            if current["state"] == "running":
                raise RuntimeError("A batch is already running.")
            if not current["available"]:
                raise RuntimeError("Set up the local model to generate studies.")
            if type(first_seed) is not int or not 0 <= first_seed <= 2**32 - TOTAL:
                raise RuntimeError("Choose a valid starting seed.")
            if on_battery():
                raise RuntimeError("Connect your Mac to power to start rendering.")
            try:
                self.output.mkdir(parents=True, exist_ok=True)
                with (self.output / ".render.lock").open("a") as lease:
                    # The worker inherits this lock until it exits, even across app restarts.
                    import fcntl
                    try:
                        fcntl.flock(lease, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    except BlockingIOError:
                        raise RuntimeError("A batch is already running.") from None
                    folder = Path(mkdtemp(dir=self.output, prefix=datetime.now().strftime("%Y%m%d-%H%M%S-")))
                    seeds = range(first_seed, first_seed + TOTAL)
                    self.process = subprocess.Popen(
                        [self.python, "-B", DRAW, "--output", folder, "--seeds", *map(str, seeds)],
                        cwd=self.engine,
                        env={**os.environ, "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                             "HF_HUB_DISABLE_TELEMETRY": "1", "PYTHONNOUSERSITE": "1"},
                        pass_fds=(lease.fileno(),),
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
            except (OSError, ImportError):
                raise RuntimeError("Could not start the local renderer.") from None
            self.expected = [folder / f"{n:02d}.png" for n in seeds]
            Thread(target=self.process.wait, daemon=True).start()
            return self._status()

    def close(self):
        with self.lock:
            if self.process and self.process.poll() is None:
                self.process.terminate()
                try:
                    self.process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    self.process.kill()
                    self.process.wait()
