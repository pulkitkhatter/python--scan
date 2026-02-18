import re
from datetime import datetime

DATE_REGEX = r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b"
MONEY_REGEX = r"-?\d{1,3}(?:,\d{3})*\.\d{2}"


def normalize_date(date_str):
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%d/%m/%y", "%d-%m-%y"):
        try:
            return datetime.strptime(date_str, fmt).strftime("%d-%m-%Y")
        except:
            continue
    return date_str


def parse_transactions(pages_text):
    transactions = []

    for page in pages_text:
        if not re.search(DATE_REGEX, page):
            continue  # Skip spurious pages

        lines = page.split("\n")
        current_transaction = None

        for line in lines:
            line = line.strip()
            if not line:
                continue

            date_match = re.search(DATE_REGEX, line)

            if date_match:
                # Save previous transaction
                if current_transaction:
                    transactions.append(current_transaction)

                date_value = normalize_date(date_match.group())
                amounts = re.findall(MONEY_REGEX, line)

                current_transaction = {
                    "Date": date_value,
                    "Transaction Type": "",
                    "Description": line,
                    "Money Out": "",
                    "Money In": "",
                    "Balance": "",
                    "Category": "",
                    "Validation Status": "OK"
                }

                if amounts:
                    if len(amounts) >= 2:
                        current_transaction["Money Out"] = amounts[0]
                        current_transaction["Balance"] = amounts[-1]
                    else:
                        current_transaction["Balance"] = amounts[0]

            else:
                # Multi-line description
                if current_transaction:
                    current_transaction["Description"] += " " + line

        if current_transaction:
            transactions.append(current_transaction)

    return transactions