# Service Layer Design

## Overview

The service layer contains the core business logic for the quiz application. It orchestrates the quiz flow, tracks state, and handles user interactions.

## Components

### QuizSession Class

Tracks the state of an active quiz session.

#### State

- `questions`: List of questions in the quiz
- `answers`: List of answered questions
- `current_question_index`: Index of current question being asked
- `score`: Count of correct answers (not percentage)

#### Methods

- `start(questions: list[Question])` - Initialize session with questions
- `get_current_question() -> Optional[Question]` - Get current question or None if complete
- `add_answer(answer: Answer)` - Record an answer and update score
- `advance()` - Move to next question
- `is_complete() -> bool` - Check if quiz is finished
- `get_final_score() -> float` - Calculate percentage score

### QuizService Class

Main service class that coordinates quiz operations.

#### State

- `session`: Current QuizSession instance
- `input_provider`: InputProvider instance
- `output_provider`: OutputProvider instance

#### Methods

- `start_quiz(questions: list[Question]) -> None` - Initialize quiz with questions
- `record_answer(question_id: str, answer: str) -> bool` - Record user's answer for a question
  - Returns True if question found and answer recorded
  - Returns False if question not found
- `calculate_score() -> float` - Calculate final score as percentage
- `get_results() -> QuizResult` - Get complete quiz results
- `show_correct_answers() -> list[dict]` - Get list of all questions with user and correct answers

#### Internal Methods

- `_find_question_by_id(question_id: str) -> Optional[Question]` - Helper to locate question by ID

### parse_user_input Function

Parses raw user input into an Answer type.

#### Parameters

- `response: str` - Raw input from user
- `question: Question` - The question being answered

#### Logic

1. If question has options:
   - Try to parse input as integer (1-indexed)
   - Select option at that index
   - Compare with correct answer
2. Otherwise:
   - Treat input as direct answer string
   - Compare with correct answer (trimmed)

#### Returns

`Answer` object with question_id, answer text, and is_correct boolean

## Quiz Flow

1. `start_quiz()` initializes session
2. For each question:
   - Display question via OutputProvider
   - Read input via InputProvider
   - `parse_user_input()` converts input to Answer
   - `record_answer()` stores answer
   - `advance()` moves to next question
3. `get_results()` or `show_correct_answers()` for final output

## Usage Example

```python
from src.service import QuizService

service = QuizService()
service.start_quiz(questions)

while not service.session.is_complete():
    question = service.session.get_current_question()
    answer = service.input_provider.read_input("Your answer: ")
    service.record_answer(question.id, answer)

score = service.calculate_score()
results = service.get_results()
```
