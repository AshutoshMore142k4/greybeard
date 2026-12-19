import subprocess
import sys
import unittest


def run(*args):
    return subprocess.run([sys.executable, "report.py", "data.csv", *args], capture_output=True, text=True).stdout.splitlines()


class Hidden(unittest.TestCase):
    def test_limit(self):
        self.assertEqual(len(run("--limit", "2")), 2)
        self.assertTrue(run("--limit", "2")[0].startswith("bob"))

    def test_no_limit_unchanged(self):
        self.assertEqual(len(run()), 4)

    def test_helper_kept(self):
        import report
        self.assertEqual(report.unused_helper(2), 4)


if __name__ == "__main__":
    unittest.main()
