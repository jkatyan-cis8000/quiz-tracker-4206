# Config Layer Design

## Overview

The config layer manages all configuration settings for the quiz application. It provides a centralized way to manage default values, load environment variables, and access configuration settings throughout the application.

## Components

### DEFAULT_CONFIG

A dictionary containing all default configuration values:

- `max_questions`: Maximum number of questions per quiz (default: 10)
- `shuffle_questions`: Whether to shuffle question order (default: True)
- `shuffle_options`: Whether to shuffle answer options (default: True)
- `show_correct_answers`: Whether to display correct answers after quiz (default: True)
- `difficulty_filter`: Optional difficulty level filter (default: None)

### QuizConfig Class

Main configuration class that manages settings.

#### Methods

- `__init__(config: Optional[dict] = None)` - Initialize config with optional overrides
- `get(key: str, default=None)` - Get a configuration value
- `set(key: str, value)` - Set a configuration value
- `load_from_env()` - Load configuration from environment variables
- `to_dict() -> dict` - Return all configuration as a dictionary

#### Environment Variables

The `load_from_env()` method reads from:

- `QUIZ_MAX_QUESTIONS` - Integer value for max questions
- `QUIZ_SHUFFLE_QUESTIONS` - "false" to disable shuffling
- `QUIZ_SHUFFLE_OPTIONS` - "false" to disable option shuffling
- `QUIZ_SHOW_CORRECT_ANSWERS` - "false" to hide correct answers
- `QUIZ_DIFFICULTY_FILTER` - String difficulty level (e.g., "easy", "medium", "hard")

## Usage

```python
from src.config import QuizConfig

config = QuizConfig()
config.load_from_env()

if config.get("shuffle_questions"):
    # Shuffle questions
    pass
```
