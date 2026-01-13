import time
from extract import extract_large_csv
from data_quality import generate_data_quality_report
from transform import transform_and_join
from load import load_to_sqlite
from analytics import run_analytics

def run_pipeline():
    start = time.time()

    print("========================================")
    print(" OLIST E-COMMERCE DATA PIPELINE START ")
    print("========================================\n")

    orders = extract_large_csv("data/raw/olist_orders_dataset.csv")
    customers = extract_large_csv("data/raw/olist_customers_dataset.csv")
    items = extract_large_csv("data/raw/olist_order_items_dataset.csv")
    payments = extract_large_csv("data/raw/olist_order_payments_dataset.csv")

    dq_reports = []
    dq_reports.append(generate_data_quality_report(orders, "ORDERS"))
    dq_reports.append(generate_data_quality_report(customers, "CUSTOMERS"))
    dq_reports.append(generate_data_quality_report(items, "ORDER ITEMS"))
    dq_reports.append(generate_data_quality_report(payments, "PAYMENTS"))

    with open("outputs/data_quality_report.txt", "w") as f:
        f.write("\n\n".join(dq_reports))

    analytics_df = transform_and_join(
        orders, customers, items, payments
    )

    load_to_sqlite(analytics_df, "orders_analytics")

    analytics_results = run_analytics()
    with open("outputs/analytics_results.txt", "w") as f:
        f.write(analytics_results)

    print(f"\n⏱ Pipeline completed in {time.time() - start:.2f} seconds")
    print("========================================")
    print(" PIPELINE EXECUTED SUCCESSFULLY ✅")
    print("========================================")

if __name__ == "__main__":
    run_pipeline()
