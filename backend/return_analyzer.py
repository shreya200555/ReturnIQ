import pandas as pd


def analyze_returns(df, columns):
    """
    Analyze return patterns from the uploaded dataset.
    """

    analysis = {}

    # Total number of returned orders
    analysis["total_returns"] = len(df)

    # Total return value
    if "price" in columns:
        price_column = columns["price"]

        df[price_column] = pd.to_numeric(
            df[price_column],
            errors="coerce"
        )

        analysis["total_return_value"] = float(
            df[price_column].sum()
        )

        analysis["average_return_value"] = float(
            df[price_column].mean()
        )

    # Most common return reasons
    if "return_reason" in columns:

        reason_column = columns["return_reason"]

        reason_counts = (
            df[reason_column]
            .value_counts()
            .to_dict()
        )

        analysis["return_reasons"] = reason_counts

        if reason_counts:
            analysis["top_return_reason"] = max(
                reason_counts,
                key=reason_counts.get
            )

    # Returns by category
    if "category" in columns:

        category_column = columns["category"]

        category_counts = (
            df[category_column]
            .value_counts()
            .to_dict()
        )

        analysis["returns_by_category"] = category_counts

    # Most returned products
    if "product" in columns:

        product_column = columns["product"]

        product_counts = (
            df[product_column]
            .value_counts()
            .to_dict()
        )

        analysis["returns_by_product"] = product_counts

    # Number of unique customers
    if "customer_id" in columns:

        customer_column = columns["customer_id"]

        analysis["unique_customers"] = int(
            df[customer_column].nunique()
        )

    return analysis