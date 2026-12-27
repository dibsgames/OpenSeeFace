from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import game_security as g


class Tests(unittest.TestCase):
    def test_all_assets(self):
        self.assertEqual(len(g.REVIEWED), 13)
        for name in g.REVIEWED:
            self.assertTrue(g.checked_bytes(g.MODELS / name))

    def test_corruption(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(g, "MODELS", Path(folder).resolve()):
            path = g.MODELS / "benchmark.bin"
            path.write_bytes(bytes(g.REVIEWED[path.name][0]))
            with self.assertRaisesRegex(ValueError, "digest"):
                g.checked_bytes(path)

    def test_nonlocal(self):
        for k in ("../benchmark.bin", "unlisted.onnx"):
            with self.assertRaises(ValueError):
                g.checked_bytes(g.MODELS / k)

    def test_cli_guards_before_camera(self):
        for flags in [[], ["--benchmark", "-1"], ["--allow-camera", "--ip", "192.0.2.1"],
                      ["--allow-camera", "-c", "movie.mp4"], ["--allow-camera", "--port", "80"],
                      ["--allow-camera", "--model-dir", "."], ["--allow-camera", "--log-data", "data"]]:
            ret = subprocess.run([sys.executable, "-S", str(Path(__file__).with_name("facetracker.py")),
                                  *flags], capture_output=True, timeout=10)
            self.assertEqual(ret.returncode, 2, ret.stderr)


if __name__ == "__main__":
    unittest.main()
