"""
Checkpointing and Resume Module.

This module provides a simple implementation of checkpointing and resume for the Acoustics Batch Pipeline.
It uses the built-in `json` module to serialize and deserialize pipeline states.
"""

import json
from tempfile import NamedTemporaryFile
from typing import Any, Dict

class Checkpointer:
    def __init__(self, state: Dict[str, Any]):
        self.state = state

    @classmethod
    def from_file(cls, file_path: str) -> 'Checkpointer':
        with open(file_path, 'r') as f:
            return cls(json.load(f))

    def save(self, file_path: str):
        with NamedTemporaryFile(delete=False) as f:
            json.dump(self.state, f)
            self._rename_file(f.name, file_path)

    @staticmethod
    def _rename_file(src: str, dst: str):
        import os
        os.replace(src, dst)


class PipelineCheckpoint:
    def __init__(self, stage: int, state: Dict[str, Any]):
        self.stage = stage
        self.state = state

    @classmethod
    def from_checkpoint(cls, checkpoint_file_path: str) -> 'PipelineCheckpoint':
        return cls.from_json(checkpoint_file_path)

    @classmethod
    def from_json(cls, json_string: str) -> 'PipelineCheckpoint':
        data = json.loads(json_string)
        return cls(data['stage'], data['state'])

    def to_checkpoint(self, file_path: str):
        checkpoint_data = {'stage': self.stage, 'state': self.state}
        with NamedTemporaryFile(delete=False) as f:
            json.dump(checkpoint_data, f)
            self._rename_file(f.name, file_path)

    @staticmethod
    def _rename_file(src: str, dst: str):
        import os
        os.replace(src, dst)


def load_checkpoint(file_path: str) -> PipelineCheckpoint:
    return PipelineCheckpoint.from_json(open(file_path).read())


def save_checkpoint(checkpoint: PipelineCheckpoint, file_path: str):
    checkpoint.to_checkpoint(file_path)
