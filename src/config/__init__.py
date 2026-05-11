from typing import Optional


DEFAULT_CONFIG = {
    "max_questions": 10,
    "shuffle_questions": True,
    "shuffle_options": True,
    "show_correct_answers": True,
    "difficulty_filter": None,
}


class QuizConfig:
    def __init__(self, config: Optional[dict] = None):
        self._config = {**DEFAULT_CONFIG}
        if config:
            self._config.update(config)

    def get(self, key: str, default=None):
        return self._config.get(key, default)

    def set(self, key: str, value):
        self._config[key] = value

    def load_from_env(self):
        import os
        if os.getenv("QUIZ_MAX_QUESTIONS"):
            try:
                self._config["max_questions"] = int(os.getenv("QUIZ_MAX_QUESTIONS"))
            except ValueError:
                pass
        if os.getenv("QUIZ_SHUFFLE_QUESTIONS") == "false":
            self._config["shuffle_questions"] = False
        if os.getenv("QUIZ_SHUFFLE_OPTIONS") == "false":
            self._config["shuffle_options"] = False
        if os.getenv("QUIZ_SHOW_CORRECT_ANSWERS") == "false":
            self._config["show_correct_answers"] = False
        if os.getenv("QUIZ_DIFFICULTY_FILTER"):
            self._config["difficulty_filter"] = os.getenv("QUIZ_DIFFICULTY_FILTER")

    def to_dict(self) -> dict:
        return {**self._config}
