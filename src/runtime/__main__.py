import argparse

from src.config import QuizConfig
from src.runtime import AppRuntime


def parse_args():
    parser = argparse.ArgumentParser(description="Quiz Application")
    parser.add_argument(
        "--category",
        type=str,
        default=None,
        help="Filter questions by category",
    )
    parser.add_argument(
        "--show-answers",
        action="store_true",
        default=False,
        help="Show correct answers after quiz",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    config = QuizConfig()
    config.load_from_env()
    if args.category:
        config.set("category_filter", args.category)
    
    runtime = AppRuntime(config)
    runtime.initialize()
    result = runtime.run()
    
    if args.show_answers:
        runtime.ui.display_correct_answers(result.answers)


if __name__ == "__main__":
    main()
