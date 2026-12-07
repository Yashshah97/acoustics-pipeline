import unittest
from tempfile import TemporaryDirectory
from typing import List

class PipelineTest(unittest.TestCase):

    def test_pipeline(self):
        class MockStage:
            def __init__(self, name: str):
                self.name = name

        pipeline = [MockStage("stage1"), MockStage("stage2")]
        with TemporaryDirectory() as tmpdir:
            checkpoint_dir = f"{tmpdir}/checkpoints"
            pipeline[0].checkpoint(checkpoint_dir)
            pipeline[1].load_checkpoint(checkpoint_dir)

    def test_pipeline_resume(self):
        class MockStage:
            def __init__(self, name: str):
                self.name = name
                self.data = None

            def process(self, data: List[str]):
                self.data = data

        pipeline = [MockStage("stage1"), MockStage("stage2")]
        with TemporaryDirectory() as tmpdir:
            checkpoint_dir = f"{tmpdir}/checkpoints"
            pipeline[0].process(["data1"])
            pipeline[0].checkpoint(checkpoint_dir)
            pipeline[1].load_checkpoint(checkpoint_dir)
            self.assertEqual(pipeline[1].data, ["data1"])

if __name__ == "__main__":
    unittest.main()
