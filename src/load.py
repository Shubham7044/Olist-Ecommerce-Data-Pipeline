from sqlalchemy import create_engine
import os

def load_to_sqlite(df, table_name):
    print("🗄 Loading data into SQLite...")

    os.makedirs("database", exist_ok=True)
    engine = create_engine("sqlite:///database/olist_pipeline.db")

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print("✔ Data loaded successfully")
