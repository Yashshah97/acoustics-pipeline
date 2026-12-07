import unittest
from acoustics_pipeline import tests_test_pipeline

class TestTestsTestPipeline(unittest.TestCase):

    def test_test_pipeline(self):
        pipeline = tests_test_pipeline.PipelineTest()
        self.assertIsInstance(pipeline, tests_test_pipeline.PipelineTest)

    def test_test_pipeline_methods(self):
        pipeline = tests_test_pipeline.PipelineTest()
        self.assertIn('test_pipeline', dir(pipeline))
        self.assertIn('test_pipeline_resume', dir(pipeline))

if __name__ == "__main__":
    unittest.main()
