from modules.pdf_reader import extract_text_from_pdf
from modules.quiz_generator import generate_mcqs

pdf_path = input("Enter your PDF path: ")

with open(pdf_path, "rb") as pdf_file:
    text = extract_text_from_pdf(pdf_file)

questions = generate_mcqs(text, number=5)

for i, q in enumerate(questions, start=1):
    print(f"\nQuestion {i}: {q['question']}")

    for option in q["options"]:
        print("-", option)

    print("Correct answer:", q["answer"])
    print("Explanation:", q["explanation"])