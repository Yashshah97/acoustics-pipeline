"""Smoke tests for checkpointing."""
import unittest

from acoustics_pipeline import checkpointing


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(checkpointing, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(checkpointing) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
