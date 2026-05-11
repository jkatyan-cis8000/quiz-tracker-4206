from typing import Optional
from src.types import Question, Answer, QuizResult
from src.providers import InputProvider, OutputProvider
from src.config import QuizConfig
from src.repo import QuestionRepository


class QuizSession:
    def __init__(self):
        self.questions: list[Question] = []
        self.answers: list[Answer] = []
        self.current_question_index: int = 0
        self.score: float = 0.0

    def start(self, questions: list[Question]):
        self.questions = questions
        self.answers = []
        self.current_question_index = 0
        self.score = 0.0

    def get_current_question(self) -> Optional[Question]:
        if 0 <= self.current_question_index < len(self.questions):
            return self.questions[self.current_question_index]
        return None

    def add_answer(self, answer: Answer):
        self.answers.append(answer)
        if answer.is_correct:
            self.score += 1

    def advance(self):
        self.current_question_index += 1

    def is_complete(self) -> bool:
        return self.current_question_index >= len(self.questions)

    def get_final_score(self) -> float:
        if len(self.questions) == 0:
            return 0.0
        return (self.score / len(self.questions)) * 100


class QuizService:
    def __init__(self, repo: QuestionRepository, config: QuizConfig):
        self.repo = repo
        self.config = config
        self.session: QuizSession = QuizSession()
        self.input_provider: InputProvider = InputProvider()
        self.output_provider: OutputProvider = OutputProvider()

    def start_quiz(self, questions: list[Question]) -> None:
        self.session.start(questions)

    def record_answer(self, question_id: str, answer: str) -> bool:
        question = self._find_question_by_id(question_id)
        if not question:
            return False
        parsed_answer = self.parse_user_input(answer, question)
        self.session.add_answer(parsed_answer)
        self.session.advance()
        return True

    def calculate_score(self) -> float:
        return self.session.get_final_score()

    def get_results(self) -> QuizResult:
        return QuizResult(
            total_questions=len(self.session.questions),
            correct_answers=int(self.session.score),
            score=self.calculate_score(),
            answers=[{"question_id": a.question_id, "answer": a.answer, "is_correct": a.is_correct} for a in self.session.answers]
        )

    def show_correct_answers(self) -> list[dict]:
        result = []
        for i, question in enumerate(self.session.questions):
            user_answer = ""
            if i < len(self.session.answers):
                user_answer = self.session.answers[i].answer
            result.append({
                "question": question,
                "user_answer": user_answer,
                "correct_answer": question.correct_answer
            })
        return result

    def _find_question_by_id(self, question_id: str) -> Optional[Question]:
        for q in self.session.questions:
            if q.id == question_id:
                return q
        return None

    def run_quiz(self) -> QuizResult:
        questions = self.repo.load_questions(category=self.config.get("category_filter"))
        
        self.output_provider.display_quiz_start(len(questions))
        
        for i, question in enumerate(questions):
            self.output_provider.display_question(question, i + 1, len(questions))
            user_answer = self.input_provider.read_input("> ")
            self.record_answer(question.id, user_answer)
            self.output_provider.display_answer_result(question, user_answer, question.correct_answer)
        
        return self.get_results()

    def parse_user_input(self, response: str, question: Question) -> Answer:
        if question.options:
            try:
                choice_index = int(response) - 1
                if 0 <= choice_index < len(question.options):
                    selected_answer = question.options[choice_index]
                    is_correct = selected_answer == question.correct_answer
                    return Answer(
                        question_id=question.id,
                        answer=selected_answer,
                        is_correct=is_correct
                    )
            except ValueError:
                pass
        is_correct = response.strip() == question.correct_answer
        return Answer(
            question_id=question.id,
            answer=response.strip(),
            is_correct=is_correct
        )
