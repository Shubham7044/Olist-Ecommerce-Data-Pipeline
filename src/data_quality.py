import numpy as np

def generate_data_quality_report(df, name):
    report = []
    report.append(f"\nDATA QUALITY REPORT: {name}\n")

    report.append("Missing Values:")
    for col, cnt in df.isnull().sum().items():
        report.append(f"{col}: {cnt}")

    report.append(f"\nDuplicate Rows: {df.duplicated().sum()}")

    numeric_cols = df.select_dtypes(include=np.number)
    report.append("\nOutliers (IQR Method):")

    for col in numeric_cols:
        Q1 = numeric_cols[col].quantile(0.25)
        Q3 = numeric_cols[col].quantile(0.75)
        IQR = Q3 - Q1
        outliers = ((numeric_cols[col] < Q1 - 1.5 * IQR) |
                    (numeric_cols[col] > Q3 + 1.5 * IQR)).sum()
        report.append(f"{col}: {outliers}")

    return "\n".join(report)
