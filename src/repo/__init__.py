import json
import os
from typing import Optional
from src.types import Question, QuizResult, Answer, QuestionType


DEFAULT_QUESTIONS_FILE = os.path.join(os.path.dirname(__file__), "questions.json")


class QuestionRepository:
    def __init__(self, questions_file: str = DEFAULT_QUESTIONS_FILE):
        self.questions_file = questions_file
        os.makedirs(os.path.dirname(self.questions_file), exist_ok=True)
        if not os.path.exists(self.questions_file):
            self._save_questions([])

    def _load_questions_data(self) -> list[dict]:
        with open(self.questions_file, "r") as f:
            return json.load(f)

    def _save_questions_data(self, data: list[dict]) -> None:
        with open(self.questions_file, "w") as f:
            json.dump(data, f, indent=2)

    def _parse_question(self, data: dict) -> Question:
        return Question(
            id=data["id"],
            text=data["text"],
            options=data.get("options"),
            correct_answer=data["correct_answer"],
            category=data["category"],
            difficulty=data["difficulty"],
        )

    def load_questions(self, category: Optional[str] = None) -> list[Question]:
        data = self._load_questions_data()
        questions = [self._parse_question(item) for item in data]
        if category is not None:
            questions = [q for q in questions if q.category == category]
        return questions

    def get_all_categories(self) -> list[str]:
        data = self._load_questions_data()
        categories = set(item["category"] for item in data)
        return sorted(list(categories))

    def add_question(self, question: Question) -> None:
        data = self._load_questions_data()
        data.append({
            "id": question.id,
            "text": question.text,
            "options": question.options,
            "correct_answer": question.correct_answer,
            "category": question.category,
            "difficulty": question.difficulty,
        })
        self._save_questions_data(data)

    def save_questions(self, questions: list[Question]) -> None:
        data = [
            {
                "id": q.id,
                "text": q.text,
                "options": q.options,
                "correct_answer": q.correct_answer,
                "category": q.category,
                "difficulty": q.difficulty,
            }
            for q in questions
        ]
        self._save_questions_data(data)
