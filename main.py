import os
from pdf_handler import extract_text_from_pdf
from parser_engine import parse_transactions
from validator import validate_transactions
from categoriser import apply_categories
from excel_exporter import export_transactions


def main():
    print("\n=== Bank Statement Processor (Offline) ===\n")

    input_path = input("Enter full path to PDF file: ").strip()

    if not os.path.exists(input_path):
        print("❌ File not found.")
        return

    print("\n[1] Extracting text...")
    pages_text = extract_text_from_pdf(input_path)

    print("[2] Parsing transactions...")
    transactions = parse_transactions(pages_text)

    print("[3] Validating...")
    transactions = validate_transactions(transactions)

    print("[4] Applying categories...")
    transactions = apply_categories(transactions)

    print("[5] Exporting to Excel...")
    export_transactions(transactions)

    print("\n✅ Done. Check output folder.")


if __name__ == "__main__":
    main()