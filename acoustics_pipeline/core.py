"""
Acoustics Batch Pipeline core module.

This module contains the main domain logic and public entry points for the pipeline.
"""

import os
from typing import List, Dict

class Stage:
    """Base class for a stage in the pipeline."""
    def __init__(self):
        self.checkpoint_file = None

    def run(self, data: Dict) -> Dict:
        raise NotImplementedError

    def save_checkpoint(self):
        if self.checkpoint_file is not None:
            with open(self.checkpoint_file, 'w') as f:
                import pickle
                pickle.dump({'data': data}, f)

    @classmethod
    def load_checkpoint(cls, checkpoint_file: str) -> Dict:
        try:
            with open(checkpoint_file, 'r') as f:
                import pickle
                return pickle.load(f)['data']
        except FileNotFoundError:
            return {}

class Pipeline:
    """Batch pipeline for sound propagation and resonance."""
    def __init__(self):
        self.stages = []

    def add_stage(self, stage: Stage) -> None:
        self.stages.append(stage)

    def run(self, data: Dict) -> List[Dict]:
        results = []
        checkpoint_file = 'checkpoint.pkl'
        for stage in self.stages:
            if os.path.exists(checkpoint_file):
                data = Stage.load_checkpoint(checkpoint_file)
            result = stage.run(data)
            results.append(result)
            stage.save_checkpoint()
        return results
