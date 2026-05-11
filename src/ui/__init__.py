from typing import Optional
from src.types import Question, QuizResult
from src.providers import InputProvider, OutputProvider


class QuizUI:
    def __init__(
        self,
        input_provider: Optional[InputProvider] = None,
        output_provider: Optional[OutputProvider] = None,
    ):
        self.input_provider = input_provider or InputProvider()
        self.output_provider = output_provider or OutputProvider()

    def display_welcome(self):
        self.output_provider.display("\n" + "=" * 50)
        self.output_provider.display("Welcome to the Quiz App!")
        self.output_provider.display("=" * 50 + "\n")

    def display_question(self, question: Question, index: int, total: int):
        self.output_provider.display_question(question, index, total)

    def get_user_answer(self, question: Question) -> str:
        if question.options:
            self.output_provider.display("\nSelect your answer (enter number):")
            answer = self.input_provider.read_input("> ")
            return answer.strip()
        else:
            self.output_provider.display("\nYour answer:")
            answer = self.input_provider.read_input("> ")
            return answer.strip()

    def display_results(self, results: QuizResult):
        self.output_provider.display_score(results.score, results.total_questions)

    def display_correct_answers(self, correct_answers: list[dict]):
        self.output_provider.display_correct_answers(correct_answers)
