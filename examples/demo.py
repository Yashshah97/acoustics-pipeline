"""Demo for Acoustics Batch Pipeline."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import acoustics_pipeline

print("Acoustics Batch Pipeline", "v" + acoustics_pipeline.__version__)
print("modules:", [m for m in dir(acoustics_pipeline) if not m.startswith('_')])
