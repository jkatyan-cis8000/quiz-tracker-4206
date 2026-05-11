from enum import Enum
from typing import Optional
from dataclasses import dataclass


class QuestionType(Enum):
    MultipleChoice = "multiple_choice"
    ShortAnswer = "short_answer"


@dataclass
class Question:
    id: str
    text: str
    options: Optional[list[str]]
    correct_answer: str
    category: str
    difficulty: str


@dataclass
class Answer:
    question_id: str
    answer: str
    is_correct: bool


@dataclass
class QuizResult:
    total_questions: int
    correct_answers: int
    score: float
    answers: list[dict]
