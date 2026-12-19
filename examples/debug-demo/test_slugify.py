import unittest

from slugify import slugify


class SlugifyTest(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_runs_collapse_to_one_hyphen(self):
        self.assertEqual(slugify("Hello,   World!!"), "hello-world")


if __name__ == "__main__":
    unittest.main()
