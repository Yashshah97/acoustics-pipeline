"""Smoke tests for stages."""
import unittest

from acoustics_pipeline import stages


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(stages, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(stages) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
