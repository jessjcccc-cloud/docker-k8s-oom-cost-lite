import subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

class TestLite(unittest.TestCase):
    def test_lite_flags_risks(self):
        res = subprocess.run([sys.executable, str(ROOT / "docker_oom_lite.py"), str(ROOT / "samples" / "docker-compose.yml")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0)
        self.assertIn("CRITICAL", res.stdout)

if __name__ == "__main__":
    unittest.main()
