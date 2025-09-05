import os
import pandas as pd

# Define directories
DATA_DIR = "data"
REPORT_DIR = "reports"

# Auto-create folders if missing
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

def process_csv_files():
    summary = []
    for filename in os.listdir(DATA_DIR):
        if filename.endswith(".csv"):
            filepath = os.path.join(DATA_DIR, filename)
            try:
                df = pd.read_csv(filepath)
                total_rows = len(df)
                total_columns = len(df.columns)
                summary.append({
                    "filename": filename,
                    "rows": total_rows,
                    "columns": total_columns
                })
            except pd.errors.EmptyDataError:
                summary.append({
                    "filename": filename,
                    "rows": 0,
                    "columns": 0,
                    "error": "Empty file"
                })
            except Exception as e:
                summary.append({
                    "filename": filename,
                    "rows": 0,
                    "columns": 0,
                    "error": f"Error: {str(e)}"
                })
    return summary

def generate_report(summary):
    report_path = os.path.join(REPORT_DIR, "summary_report.csv")
    pd.DataFrame(summary).to_csv(report_path, index=False)
    return report_path