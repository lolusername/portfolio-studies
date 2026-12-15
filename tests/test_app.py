"""App checks use an empty model directory. No weights, network or GPU required."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app import ROOT, create_app


class GalleryTest(unittest.TestCase):
    def setUp(self):
        self.home = Path(self.enterContext(TemporaryDirectory()))
        self.output = self.home / "renders"
        app = create_app(self.home, self.output)
        self.client = self.enterContext(TestClient(app, base_url="http://127.0.0.1:8000"))

    def test_gallery_without_model(self):
        response = self.client.get("/")
        self.assertEqual(200, response.status_code)
        self.assertIn("Portfolio Studies", response.text)
        data = self.client.get("/api/gallery").json()
        self.assertFalse(data["job"]["available"])
        self.assertEqual([item["seed"] for item in data["studies"]], [1, 2, 3, 4])
        self.assertEqual(len(data["originals"]), 12)
        for item in data["studies"] + data["originals"]:
            self.assertTrue(item["alt"])
            self.assertEqual(self.client.get(item["url"]).status_code, 200)
        self.assertEqual(self.client.post("/api/generate",
                         headers={"X-Portfolio-Action": "generate"}).status_code, 409)

    def test_ready_pairs_and_next_batch(self):
        out = self.output / "batch"
        out.mkdir(parents=True)
        contents = (ROOT / "images/seeds/02.png").read_bytes()
        (out / "05.png").write_bytes(contents)
        (out / "06.png").write_bytes(b"unfinished")
        (out / "05.json").write_text(json.dumps({"seed": 5}))
        (out / "07.png").symlink_to(out / "05.png")
        (out / "07.json").write_text(json.dumps({"seed": 7}))
        self.assertEqual(self.client.get("/api/studies/05.png").content, contents)
        for n in (6, 7):
            self.assertEqual(self.client.get(f"/api/studies/{n}.png").status_code, 404)
        self.assertEqual(self.client.get("/api/gallery").json()["studies"][-1]["seed"], 5)
        with patch("app.Jobs.start", return_value={"state": "running"}) as start:
            response = self.client.post("/api/generate", headers={
                "Origin": "http://127.0.0.1:8000", "X-Portfolio-Action": "generate"})
            self.assertEqual(202, response.status_code)
            start.assert_called_once_with(6)

    def test_only_local_requests_start_jobs(self):
        self.assertEqual(self.client.get("/.local/engine/image-only.safetensors").status_code, 404)
        self.assertEqual(self.client.post("/api/generate").status_code, 403)
        self.assertEqual(self.client.post("/api/generate", headers={
            "X-Portfolio-Action": "generate", "Origin": "https://example.org"
        }).status_code, 403)
        self.assertEqual(self.client.get("/", headers={"Host": "example.org"}).status_code, 400)
