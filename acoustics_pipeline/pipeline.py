class Pipeline:
    """
    A multi-stage batch pipeline with checkpointing and resume support.

    Attributes:
        stages (list): List of stage functions.
        checkpoint_file (str): File path to store the current stage index.
        resume (bool): Flag to indicate whether to resume from a previous run.
    """

    def __init__(self, stages, checkpoint_file='checkpoint.txt', resume=False):
        """
        Initialize the pipeline with a list of stage functions and an optional
        checkpoint file.

        Args:
            stages (list): List of stage functions.
            checkpoint_file (str, optional): File path to store the current stage index. Defaults to 'checkpoint.txt'.
            resume (bool, optional): Flag to indicate whether to resume from a previous run. Defaults to False.
        """
        self.stages = stages
        self.checkpoint_file = checkpoint_file
        self.resume = resume

    def run(self):
        """
        Run the pipeline with the provided stage functions.

        Returns:
            bool: Whether the pipeline completed successfully.
        """
        if self.resume and os.path.exists(self.checkpoint_file):
            with open(self.checkpoint_file, 'r') as f:
                checkpoint_index = int(f.read())
                for i in range(checkpoint_index, len(self.stages)):
                    try:
                        result = self.stages[i]()
                        if not result:
                            return False
                    except Exception as e:
                        print(f"Error at stage {i}: {str(e)}")
                        return False
        else:
            for i, func in enumerate(self.stages):
                try:
                    result = func()
                    if not result:
                        with open(self.checkpoint_file, 'w') as f:
                            f.write(str(i))
                        return False
                except Exception as e:
                    print(f"Error at stage {i}: {str(e)}")
                    with open(self.checkpoint_file, 'w') as f:
                        f.write(str(i))
                    return False

        return True

    def add_stage(self, func):
        """
        Add a new stage function to the pipeline.

        Args:
            func (function): Stage function to be added.
        """
        self.stages.append(func)
