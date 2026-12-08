
from modules.pdf_reader import extract_text_from_pdf

pdf_path = input("Enter your PDF file path: ")

with open(pdf_path, "rb") as pdf_file:
    text = extract_text_from_pdf(pdf_file)

print("\nSTUDYMATE AI - EXTRACTED TEXT")
print(text)
