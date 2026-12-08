
from modules.quiz_evaluator import evaluate_quiz

questions = [
    {
        "question": "What is Python?",
        "answer": "A programming language",
        "explanation": "Python is a high-level programming language."
    },
    {
        "question": "Which keyword defines a function?",
        "answer": "def",
        "explanation": "The def keyword defines a function in Python."
    }
]

user_answers = [
    "A programming language",
    "def"
]

result = evaluate_quiz(questions, user_answers)

print("Quiz Results")
print("Score:", result["score"], "/", result["total"])
print("Percentage:", result["percentage"], "%")

for item in result["results"]:
    print(item["question"])
    print("Correct:", item["is_correct"])
    print("Explanation:", item["explanation"])
