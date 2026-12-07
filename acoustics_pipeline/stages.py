"""
Module defining various stages of sound propagation and resonance.

Each stage is a callable function that takes in input data and returns the processed output.
Stages can be chained together to form a pipeline for complex acoustics computations.

The following stages are implemented:

* `propagate_sound`: Simulates sound wave propagation through a medium.
* `calculate_resonance`: Calculates resonance frequencies of an enclosed space.
* `apply_absorption`: Applies absorption coefficients to sound waves based on material properties.
"""

class Stage:
    """Base class for all pipeline stages."""
    
    def __init__(self, name):
        self.name = name

    def process(self, data):
        """Process input data and return output.

        Args:
            data (dict): Input data dictionary.

        Returns:
            dict: Processed output data.
        """
        raise NotImplementedError("Subclasses must implement this method")


class PropagateSound(Stage):
    """Simulates sound wave propagation through a medium."""

    def process(self, data):
        # Simulate propagation using a simple model
        distance = data['distance']
        speed = 343.0  # Speed of sound in air (m/s)
        time = distance / speed
        return {'time': time}


class CalculateResonance(Stage):
    """Calculates resonance frequencies of an enclosed space."""

    def process(self, data):
        # Calculate resonance frequencies using a simple model
        length = data['length']
        width = data['width']
        height = data['height']
        frequency = 1.0 / (2 * length)
        return {'frequency': frequency}


class ApplyAbsorption(Stage):
    """Applies absorption coefficients to sound waves based on material properties."""

    def process(self, data):
        # Apply absorption using a simple model
        coefficient = data['coefficient']
        intensity = data['intensity']
        absorbed_intensity = intensity * coefficient
        return {'absorbed_intensity': absorbed_intensity}


# Example usage:
if __name__ == '__main__':
    pipeline_stages = [
        PropagateSound('propagation'),
        CalculateResonance('resonance'),
        ApplyAbsorption('absorption')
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

    print(output_data)
