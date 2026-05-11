# Providers Layer Design

## Overview

The providers layer handles input/output operations with the user. It abstracts the I/O mechanisms to keep business logic separate from presentation concerns.

## Components

### InputProvider Class

Handles reading user input from the CLI.

#### Methods

- `read_input(prompt: Optional[str] = None) -> str` - Read a line of input from the user, optionally displaying a prompt

#### Usage

```python
from src.providers import InputProvider

provider = InputProvider()
user_input = provider.read_input("Enter your answer: ")
```

### OutputProvider Class

Handles displaying information to the user via print statements.

#### Methods

- `display(message: str)` - Display a generic message
- `display_quiz_start(total_questions: int)` - Display quiz start banner
- `display_question(question: Question, index: int, total: int)` - Display current question with context
- `display_answer_result(question: Question, answer: str, is_correct: bool)` - Show result of user's answer
- `display_score(score: float, total: int)` - Display final score
- `display_correct_answers(questions_with_answers: list[dict])` - Show all questions with correct answers

#### Usage

```python
from src.providers import OutputProvider

provider = OutputProvider()
provider.display_quiz_start(10)
provider.display_question(question, 1, 10)
```

## Design Principles

- All I/O goes through provider classes
- OutputProvider uses only `print()` as specified
- InputProvider abstracts input source (can be extended for testing)
- No business logic in providers
- Providers are stateless and can be instantiated as needed
