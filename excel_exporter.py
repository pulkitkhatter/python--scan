import pandas as pd
import os


def export_transactions(transactions):
    df = pd.DataFrame(transactions)

    output_dir = os.path.join("BankStatementTool", "output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "Statement_Output.xlsx")

    df.to_excel(output_path, index=False)

    print(f"Excel saved at: {output_path}")