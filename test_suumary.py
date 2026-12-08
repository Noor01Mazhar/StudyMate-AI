
from modules.pdf_reader import extract_text_from_pdf
from modules.summarizer import summarize_text

pdf_path = input("Enter your PDF file path: ")

try:
    with open(pdf_path, "rb") as pdf_file:
        extracted_text = extract_text_from_pdf(pdf_file)

    if extracted_text.startswith("PDF Reading Error:"):
        print(extracted_text)

    else:
        print("\nGenerating summary...")

        summary = summarize_text(extracted_text)

        print("\n===== STUDYMATE AI SUMMARY =====")
        print(summary)

except FileNotFoundError:
    print("Error: PDF file not found.")

except Exception as e:
    print("Error:", e)

from modules.pdf_reader import extract_text_from_pdf
from modules.summarizer import summarize_text

pdf_path = input("Enter your PDF file path: ")

try:
    with open(pdf_path, "rb") as pdf_file:
        extracted_text = extract_text_from_pdf(pdf_file)

    if extracted_text.startswith("PDF Reading Error:"):
        print(extracted_text)

    else:
        print("\nGenerating summary...")

        summary = summarize_text(extracted_text)

        print("\n===== STUDYMATE AI SUMMARY =====")
        print(summary)

except FileNotFoundError:
    print("Error: PDF file not found.")

except Exception as e:
    print("Error:", e)
