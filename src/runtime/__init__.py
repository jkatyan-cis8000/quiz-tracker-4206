from src.config import QuizConfig
from src.repo import QuestionRepository
from src.service import QuizService
from src.ui import QuizUI
from src.types import QuizResult
from src.providers import InputProvider, OutputProvider


class AppRuntime:
    def __init__(self, config: QuizConfig):
        self.config = config
        self.repo = QuestionRepository()
        self.input_provider = InputProvider()
        self.output_provider = OutputProvider()
        self.ui: QuizUI | None = None
        self.service: QuizService | None = None

    def initialize(self):
        self.ui = QuizUI(
            input_provider=self.input_provider,
            output_provider=self.output_provider
        )
        self.service = QuizService(self.repo, self.config)

    def run(self) -> QuizResult:
        if not self.service or not self.ui:
            raise RuntimeError("Runtime not initialized. Call initialize() first.")
        return self.service.run_quiz()

    def cleanup(self):
        pass
