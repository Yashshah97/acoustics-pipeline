import unittest
from acoustics_pipeline import pipeline

class TestPipeline(unittest.TestCase):

    def test_init(self):
        stages = [lambda: True, lambda: False]
        p = pipeline.Pipeline(stages)
        self.assertEqual(p.stages, stages)

    def test_run_resume(self):
        stages = [lambda: True, lambda: False]
        with open('checkpoint.txt', 'w') as f:
            f.write('1')
        p = pipeline.Pipeline(stages, checkpoint_file='checkpoint.txt', resume=True)
        self.assertFalse(p.run())

    def test_run_no_resume(self):
        stages = [lambda: True, lambda: False]
        p = pipeline.Pipeline(stages)
        self.assertFalse(p.run())

    def test_add_stage(self):
        stages = []
        p = pipeline.Pipeline(stages)
        p.add_stage(lambda: True)
        self.assertEqual(len(p.stages), 1)

if __name__ == '__main__':
    unittest.main()
