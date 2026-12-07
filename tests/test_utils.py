import unittest
from acoustics_pipeline import utils

class TestUtils(unittest.TestCase):
    def test_load_config(self):
        config = {'key': 'value'}
        with open('test.json', 'w') as f:
            json.dump(config, f)
        self.assertEqual(utils.load_config('test.json'), config)

    def test_get_timestamp(self):
        timestamp1 = utils.get_timestamp()
        timestamp2 = utils.get_timestamp()
        self.assertNotEqual(timestamp1, timestamp2)

    def test_create_checkpoint_dir(self):
        output_dir = 'test_output'
        checkpoint_dir = utils.create_checkpoint_dir(output_dir)
        self.assertTrue(os.path.exists(checkpoint_dir))

    def test_parse_stage(self):
        stage_str = 'stage:arg1,arg2'
        stage_name, args = utils.parse_stage(stage_str)
        self.assertEqual(stage_name, 'stage')
        self.assertEqual(args, ['arg1', 'arg2'])

    def test_format_stage(self):
        stage_name = 'stage'
        args = ['arg1', 'arg2']
        formatted_stage = utils.format_stage((stage_name, args))
        self.assertEqual(formatted_stage, f'stage:arg1,arg2')

if __name__ == '__main__':
    unittest.main()
