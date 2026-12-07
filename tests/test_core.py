import unittest
from acoustics_pipeline import core

class TestCore(unittest.TestCase):
    def test_stage_run(self):
        stage = core.Stage()
        data = {'foo': 'bar'}
        result = stage.run(data)
        self.assertEqual(result, data)

    def test_stage_load_checkpoint(self):
        checkpoint_file = 'checkpoint.pkl'
        with open(checkpoint_file, 'w') as f:
            import pickle
            pickle.dump({'data': {}}, f)
        loaded_data = core.Stage.load_checkpoint(checkpoint_file)
        self.assertEqual(loaded_data, {})
        os.remove(checkpoint_file)

    def test_pipeline_run(self):
        stage1 = core.Stage()
        stage2 = core.Stage()
        pipeline = core.Pipeline()
        pipeline.add_stage(stage1)
        pipeline.add_stage(stage2)
        data = {'foo': 'bar'}
        results = pipeline.run(data)
        self.assertEqual(len(results), 2)

if __name__ == '__main__':
    unittest.main()
