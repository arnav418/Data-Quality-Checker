import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font

def generate_report(issues):
    file_path = "reports/data_quality_report.xlsx"

    df = pd.DataFrame(issues, columns=["Issues"])
    df.to_excel(file_path, index=False)

    wb = load_workbook(file_path)
    ws = wb.active

    # Style header
    ws["A1"].font = Font(bold=True)

    # Color issues
    for row in range(2, len(issues) + 2):
        ws[f"A{row}"].font = Font(color="FF0000")

    wb.save(file_path)

    print("✅ Styled report generated!")