import pandas as pd


def calculate_product_risk(df, columns):
    """
    Calculate an explainable return-risk score for each product.

    Risk is based on:
    - Return frequency
    - Defective return percentage
    - Financial impact
    """

    product_col = columns["product"]
    reason_col = columns["return_reason"]
    price_col = columns["price"]

    results = []

    if df.empty:
        return []

    total_return_value = df[price_col].sum()

    for product, group in df.groupby(product_col):

        return_count = len(group)

        defective_count = (
            group[reason_col]
            .astype(str)
            .str.lower()
            .eq("defective")
            .sum()
        )

        financial_impact = group[price_col].sum()

        # ==========================================
        # 1. RETURN FREQUENCY SCORE (0-40)
        # ==========================================

        frequency_percentage = (
            return_count / len(df)
        ) * 100

        frequency_score = min(
            frequency_percentage * 2.5,
            40
        )

        # ==========================================
        # 2. DEFECT SCORE (0-40)
        # ==========================================

        if return_count > 0:

            defective_percentage = (
                defective_count / return_count
            ) * 100

        else:

            defective_percentage = 0

        defect_score = min(
            defective_percentage * 0.4,
            40
        )

        # ==========================================
        # 3. FINANCIAL IMPACT SCORE (0-20)
        # ==========================================

        financial_percentage = (
            financial_impact / total_return_value
        ) * 100

        financial_score = min(
            financial_percentage * 2,
            20
        )

        # ==========================================
        # FINAL SCORE
        # ==========================================

        risk_score = round(
            frequency_score
            + defect_score
            + financial_score
        )

        risk_score = min(
            risk_score,
            100
        )

        # ==========================================
        # RISK LEVEL
        # ==========================================

        if risk_score >= 60:

            risk_level = "HIGH"

        elif risk_score >= 35:

            risk_level = "MEDIUM"

        else:

            risk_level = "LOW"

        # ==========================================
        # PRIMARY RETURN REASON
        # ==========================================

        reason_counts = (
            group[reason_col]
            .value_counts()
        )

        if not reason_counts.empty:

            primary_reason = (
                reason_counts.index[0]
            )

        else:

            primary_reason = "Unknown"

        # ==========================================
        # RESULT
        # ==========================================

        results.append({

            "product": product,

            "return_count": int(
                return_count
            ),

            "defective_returns": int(
                defective_count
            ),

            "defective_percentage": float(
                round(defective_percentage, 1)
        ),

            "financial_impact": float(
                financial_impact
            ),

            "primary_reason": primary_reason,

            "risk_score": int(
                risk_score
            ),

            "risk_level": risk_level

        })

    # Highest-risk products first

    results.sort(
        key=lambda x: x["risk_score"],
        reverse=True
    )

    return results