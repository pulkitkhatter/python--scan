def validate_transactions(transactions):
    for txn in transactions:

        if not txn["Balance"]:
            txn["Validation Status"] = "MISSING_BALANCE"

        if txn["Money Out"] and txn["Money In"]:
            txn["Validation Status"] = "AMBIGUOUS_AMOUNT"

        if not txn["Date"]:
            txn["Validation Status"] = "INVALID_DATE"

    return transactions