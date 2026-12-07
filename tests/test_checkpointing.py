import unittest
from acoustics_pipeline import checkpointing
import tempfile
import os

class TestCheckpointing(unittest.TestCase):
    def test_load_checkpoint(self):
        with tempfile.NamedTemporaryFile(suffix='.json') as f:
            data = {'stage': 1, 'state': {}}
            json.dump(data, f)
            f.flush()
            checkpoint = checkpointing.load_checkpoint(f.name)
            self.assertEqual(checkpoint.stage, 1)
            self.assertEqual(checkpoint.state, {})

    def test_save_checkpoint(self):
        with tempfile.NamedTemporaryFile(suffix='.json') as f:
            checkpoint = checkpointing.PipelineCheckpoint(1, {})
            checkpoint.to_checkpoint(f.name)
            with open(f.name) as g:
                data = json.load(g)
                self.assertEqual(data['stage'], 1)
                self.assertEqual(data['state'], {})

    def test_checkpointer(self):
        state = {'foo': 'bar'}
        checkpointer = checkpointing.Checkpointer(state)
        temp_file_path = tempfile.NamedTemporaryFile(suffix='.json').name
        checkpointer.save(temp_file_path)
        with open(temp_file_path) as f:
            loaded_state = json.load(f)
            self.assertEqual(loaded_state, state)

if __name__ == '__main__':
    unittest.main()
