from typing import Optional
from src.types import Question


class InputProvider:
    def read_input(self, prompt: Optional[str] = None) -> str:
        if prompt:
            print(prompt, end="")
        return input()


class OutputProvider:
    def display(self, message: str):
        print(message)

    def display_quiz_start(self, total_questions: int):
        print(f"\n{'=' * 50}")
        print(f"QUIZ STARTED - {total_questions} questions")
        print(f"{'=' * 50}\n")

    def display_question(self, question: Question, index: int, total: int):
        print(f"Question {index}/{total}:")
        print(f"  Category: {question.category} | Difficulty: {question.difficulty}")
        print(f"  {question.text}")
        if question.options:
            for i, option in enumerate(question.options):
                print(f"    {i + 1}. {option}")

    def display_answer_result(self, question: Question, answer: str, is_correct: bool):
        if is_correct:
            print(f"  ✓ Correct!")
        else:
            print(f"  ✗ Incorrect. The correct answer was: {question.correct_answer}")
        print()

    def display_score(self, score: float, total: int):
        print(f"\nFinal Score: {score:.2f}% ({total} questions)")

    def display_correct_answers(self, questions_with_answers: list[dict]):
        print(f"\n{'=' * 50}")
        print("CORRECT ANSWERS")
        print(f"{'=' * 50}\n")
        for item in questions_with_answers:
            question = item["question"]
            user_answer = item["user_answer"]
            correct_answer = item["correct_answer"]
            print(f"Q: {question.text}")
            print(f"  Your answer: {user_answer}")
            print(f"  Correct answer: {correct_answer}")
            print()
