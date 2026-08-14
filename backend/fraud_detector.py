def detect_suspicious_returns(df, columns):
    """
    Detect customers with unusually high return activity.
    """

    suspicious_customers = []

    if "customer_id" not in columns:
        return suspicious_customers

    customer_column = columns["customer_id"]

    # Count orders/returns for each customer
    customer_counts = df[customer_column].value_counts()

    # Calculate average number of returns per customer
    average_returns = customer_counts.mean()

    # Flag customers whose return count is significantly
    # higher than the average
    threshold = max(3, average_returns * 2)

    for customer_id, return_count in customer_counts.items():

        if return_count >= threshold:

            suspicious_customers.append({
                "customer_id": customer_id,
                "return_count": int(return_count),
                "reason": "Unusually high number of returns"
            })

    return suspicious_customers