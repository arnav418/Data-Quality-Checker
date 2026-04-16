import pandas as pd
import json

def load_rules():
    with open("config/rules.json") as f:
        return json.load(f)

def validate_data(df):
    rules = load_rules()
    issues = []

    # Null check
    nulls = df.isnull().sum().sum()
    if nulls > 0:
        issues.append(f"Null values found: {nulls}")

    # Duplicate check
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        issues.append(f"Duplicate rows: {duplicates}")

    # Rule-based validation
    for col, rule in rules.items():
        if "min" in rule:
            if (df[col] < rule["min"]).any():
                issues.append(f"{col} has values below {rule['min']}")

        if "max" in rule:
            if (df[col] > rule["max"]).any():
                issues.append(f"{col} has values above {rule['max']}")

    return issues