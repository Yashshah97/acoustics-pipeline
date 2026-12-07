import unittest
from acoustics_pipeline import stages

class TestStages(unittest.TestCase):

    def test_stage_process(self):
        stage = stages.PropagateSound('propagation')
        data = {'distance': 10}
        result = stage.process(data)
        self.assertIn('time', result)

    def test_stage_name(self):
        stage = stages.CalculateResonance('resonance')
        self.assertEqual(stage.name, 'resonance')

    def test_pipeline_stages(self):
        pipeline_stages = [
            stages.PropagateSound('propagation'),
            stages.CalculateResonance('resonance'),
            stages.ApplyAbsorption('absorption')
        ]
        input_data = {
            'distance': 10,
            'length': 2.0,
            'width': 1.5,
            'height': 3.0,
            'coefficient': 0.5,
            'intensity': 100
        }
        output_data = input_data.copy()
        for stage in pipeline_stages:
            output_data = stage.process(output_data)
        self.assertIn('time', output_data)

if __name__ == '__main__':
    unittest.main()
