import json
import os


def apply_categories(transactions):
    config_path = os.path.join("BankStatementTool", "config", "category_rules.json")

    with open(config_path, "r") as f:
        rules = json.load(f)

    for txn in transactions:
        txn["Category"] = "Uncategorised"

        description_upper = txn["Description"].upper()

        for keyword, category in rules.items():
            if keyword in description_upper:
                txn["Category"] = category
                break

    return transactions