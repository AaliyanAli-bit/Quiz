class Question:
    def __init__(self, prompt, options, answer):
        self.prompt = prompt
        self.options = options
        self.answer = answer

    def check_answer(self, user_choice):
        return user_choice.strip().upper() == self.answer.upper()


class QuizGame:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0

    def run_quiz(self):
        print("====================================")
        print("       PYTHON KNOWLEDGE QUIZ        ")
        print("====================================\n")

        for index, q in enumerate(self.questions, start=1):
            print(f"Question {index}: {q.prompt}")
            for opt in q.options:
                print(f"  {opt}")

            user_input = input("\nEnter your choice (A, B, C, or D): ")

            if q.check_answer(user_input):
                print("Status: Correct!\n")
                self.score += 1
            else:
                print(f"Status: Incorrect. The correct answer was {q.answer}.\n")

        self.display_summary()

    def display_summary(self):
        total = len(self.questions)
        percentage = (self.score / total) * 100

        print("====================================")
        print("            FINAL RESULTS           ")
        print("====================================")
        print(f"Total Questions: {total}")
        print(f"Correct Answers: {self.score}")
        print(f"Final Score: {percentage:.1f}%\n")

        if percentage == 100:
            print("Performance: Perfect Score!")
        elif percentage >= 70:
            print("Performance: Great Job!")
        else:
            print("Performance: Keep Practicing!")
        print("====================================")


def main():
    quiz_data = [
        Question(
            "Which keyword is used to define a function in Python?",
            ["A) func", "B) def", "C) define", "D) function"],
            "B",
        ),
        Question(
            "Which data type is immutable in Python?",
            ["A) List", "B) Dictionary", "C) Set", "D) Tuple"],
            "D",
        ),
        Question(
            "What is the correct constructor method in a Python class?",
            ["A) __init__()", "B) __construct__()", "C) init()", "D) main()"],
            "A",
        ),
        Question(
            "Which function returns the length of a list or string?",
            ["A) count()", "B) size()", "C) len()", "D) length()"],
            "C",
        ),
        Question(
            "What keyword is used to exit a loop prematurely?",
            ["A) exit", "B) pass", "C) continue", "D) break"],
            "D",
        ),
    ]

    game = QuizGame(quiz_data)
    game.run_quiz()


if __name__ == "__main__":
    main()