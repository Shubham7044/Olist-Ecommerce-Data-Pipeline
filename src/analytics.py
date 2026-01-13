from sqlalchemy import create_engine, text

def run_analytics():
    engine = create_engine("sqlite:///database/olist_pipeline.db")

    queries = {
        "Orders by State": """
            SELECT customer_state, COUNT(*) 
            FROM orders_analytics
            GROUP BY customer_state;
        """,

        "Revenue by State": """
            SELECT customer_state, SUM(payment_value)
            FROM orders_analytics
            GROUP BY customer_state;
        """,

        "Average Order Value": """
            SELECT AVG(payment_value) FROM orders_analytics;
        """
    }

    results = []
    with engine.connect() as conn:
        for title, query in queries.items():
            results.append(f"\n{title}")
            res = conn.execute(text(query)).fetchall()
            results.append(str(res))

    return "\n".join(results)
