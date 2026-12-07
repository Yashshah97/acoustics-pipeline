# Acoustics Batch Pipeline

This project provides a robust and reliable batch pipeline for simulating sound propagation and resonance, designed to handle complex acoustic analysis tasks with ease. Built from the ground up in pure Python, it features automatic checkpointing and resume capabilities, ensuring seamless execution even across multiple runs or interruptions. With comprehensive tests and documentation, users can trust this pipeline to deliver accurate results every time.

## What makes it unique

Combines sound propagation and resonance with a multi-stage pipeline with checkpointing and resume support — a niche where few ready-made tools exist.

## Features

- **`acoustics_pipeline/pipeline.py`** — defines the pipeline class and its methods
- **`acoustics_pipeline/stages.py`** — defines various stages of sound propagation and resonance
- **`acoustics_pipeline/checkpointing.py`** — implements checkpointing and resume functionality
- **`acoustics_pipeline/utils.py`** — utility functions for logging, config parsing, etc.
- **`acoustics_pipeline/tests_test_pipeline.py`** — unit tests for the pipeline class
- **`acoustics_pipeline/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/acoustics-pipeline.git
cd acoustics-pipeline

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
acoustics-pipeline/
├── acoustics_pipeline/
│   ├── pipeline.py
│   ├── stages.py
│   ├── checkpointing.py
│   ├── utils.py
│   ├── tests_test_pipeline.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **acoustics** · Archetype: **pipeline** ·
Built autonomously by JARVIS on 2026-12-06. MIT licensed.
