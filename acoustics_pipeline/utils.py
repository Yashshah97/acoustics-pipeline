"""
Utility functions for the Acoustics Batch Pipeline.
"""

import json
import os
from datetime import datetime

def load_config(filename):
    """
    Load configuration from a JSON file.

    Args:
        filename (str): Path to the configuration file.

    Returns:
        dict: Configuration dictionary.
    """
    with open(filename, 'r') as f:
        return json.load(f)

def get_timestamp():
    """
    Get a timestamp in the format YYYY-MM-DDTHH:MM:SS.sssZ.

    Returns:
        str: Timestamp string.
    """
    return datetime.utcnow().isoformat() + 'Z'

def create_checkpoint_dir(output_dir):
    """
    Create a checkpoint directory with a unique name based on the current timestamp.

    Args:
        output_dir (str): Output directory path.

    Returns:
        str: Path to the created checkpoint directory.
    """
    checkpoint_dir = os.path.join(output_dir, 'checkpoints', get_timestamp())
    os.makedirs(checkpoint_dir)
    return checkpoint_dir

def parse_stage(stage_str):
    """
    Parse a stage string into its name and parameters.

    Args:
        stage_str (str): Stage string in the format "name:arg1,arg2,...".

    Returns:
        tuple: (stage_name, args) where stage_name is the stage name and args is a list of arguments.
    """
    parts = stage_str.split(':')
    if len(parts) != 2:
        raise ValueError("Invalid stage string")
    stage_name, args = parts
    return stage_name, [arg.strip() for arg in args.split(',')]

def format_stage(stage):
    """
    Format a stage into its name and parameters.

    Args:
        stage (tuple): (stage_name, args) where stage_name is the stage name and args is a list of arguments.

    Returns:
        str: Stage string in the format "name:arg1,arg2,...".
    """
    return f"{stage[0]}:{','.join(stage[1])}"
