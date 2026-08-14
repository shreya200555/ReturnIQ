def analyze_root_causes(df, columns):

    category_col = columns["category"]
    reason_col = columns["return_reason"]
    product_col = columns["product"]
    price_col = columns["price"]

    results = []

    for category, group in df.groupby(category_col):

        return_count = len(group)

        reason_counts = group[reason_col].value_counts()

        if reason_counts.empty:
            continue

        primary_reason = reason_counts.index[0]

        primary_reason_count = int(
            reason_counts.iloc[0]
        )

        primary_reason_percentage = round(
            (primary_reason_count / return_count) * 100,
            1
        )

        financial_impact = float(
            group[price_col].sum()
        )

        affected_products = (
            group[product_col]
            .value_counts()
            .head(5)
            .index
            .tolist()
        )

        results.append({
            "category": category,
            "return_count": int(return_count),
            "primary_reason": primary_reason,
            "primary_reason_count": primary_reason_count,
            "primary_reason_percentage": float(
                primary_reason_percentage
            ),
            "financial_impact": financial_impact,
            "affected_products": affected_products
        })

    results.sort(
        key=lambda x: x["return_count"],
        reverse=True
    )

    return results