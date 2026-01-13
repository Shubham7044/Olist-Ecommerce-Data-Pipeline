def transform_and_join(orders, customers, items, payments):
    print("🧹 Transforming & joining datasets...")

    # Select required columns
    orders = orders[[
        "order_id", "customer_id", "order_status",
        "order_purchase_timestamp"
    ]]

    customers = customers[[
        "customer_id", "customer_city", "customer_state"
    ]]

    items = items[[
        "order_id", "price", "freight_value"
    ]]

    payments = payments[[
        "order_id", "payment_value"
    ]]

    # Aggregate items per order
    items_agg = items.groupby("order_id").agg({
        "price": "sum",
        "freight_value": "sum"
    }).reset_index()

    # Aggregate payments per order
    payments_agg = payments.groupby("order_id").agg({
        "payment_value": "sum"
    }).reset_index()

    # Join everything
    df = orders.merge(customers, on="customer_id", how="left") \
               .merge(items_agg, on="order_id", how="left") \
               .merge(payments_agg, on="order_id", how="left")

    print("✔ Transformation completed")
    return df
