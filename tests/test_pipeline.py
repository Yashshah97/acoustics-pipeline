"""Smoke tests for pipeline."""
import unittest

from acoustics_pipeline import pipeline


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(pipeline, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(pipeline) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
