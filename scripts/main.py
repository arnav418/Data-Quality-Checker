import pandas as pd
from validator import validate_data
from report_generator import generate_report
from db_logger import log_issues

def main():
    print("📂 Loading data...")
    df = pd.read_csv("data/sample_data.csv")

    print("🔍 Validating data...")
    issues = validate_data(df)

    print("📊 Generating report...")
    generate_report(issues)

    print("🗄️ Logging issues to DB...")
    log_issues(issues)   # 🔥 ADD THIS LINE

    print("✅ Data Quality Check Completed!")

if __name__ == "__main__":
    main()