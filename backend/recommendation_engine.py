def generate_recommendations(
    analysis,
    product_risks,
    root_causes,
    suspicious_customers
):

    recommendations = []

    # ---------------------------------------
    # CATEGORY / ROOT CAUSE RECOMMENDATIONS
    # ---------------------------------------

    for cause in root_causes:

        category = cause["category"]
        reason = cause["primary_reason"]
        percentage = cause["primary_reason_percentage"]

        if percentage < 40:
            continue

        if reason == "Defective":

            recommendations.append({
                "priority": "HIGH",
                "category": category,
                "issue": "High defective-return rate",
                "action": (
                    f"Investigate supplier quality and "
                    f"pre-shipment QA for {category} products."
                )
            })

        elif reason == "Wrong Size":

            recommendations.append({
                "priority": "HIGH",
                "category": category,
                "issue": "Sizing-related returns",
                "action": (
                    f"Improve sizing charts and fit guidance "
                    f"for {category} products."
                )
            })

        elif reason == "Not as Expected":

            recommendations.append({
                "priority": "MEDIUM",
                "category": category,
                "issue": "Expectation mismatch",
                "action": (
                    f"Improve product images, specifications, "
                    f"dimensions and descriptions for {category}."
                )
            })

        elif reason == "Changed Mind":

            recommendations.append({
                "priority": "LOW",
                "category": category,
                "issue": "High changed-mind returns",
                "action": (
                    f"Review product discovery and product-page "
                    f"information for {category}."
                )
            })


    # ---------------------------------------
    # PRODUCT RECOMMENDATIONS
    # ---------------------------------------

    for product in product_risks:

        if product["risk_level"] != "HIGH":
            continue

        recommendations.append({
            "priority": "HIGH",
            "category": "Product",
            "issue": (
                f'{product["product"]} has a '
                f'risk score of {product["risk_score"]}.'
            ),
            "action": (
                f'Review {product["product"]} for quality, '
                f'listing accuracy and return patterns.'
            )
        })


    # ---------------------------------------
    # CUSTOMER RECOMMENDATIONS
    # ---------------------------------------

    for customer in suspicious_customers:

        recommendations.append({
            "priority": "MEDIUM",
            "category": "Customer",
            "issue": (
                f'Customer {customer["customer_id"]} '
                f'has unusually high return activity.'
            ),
            "action": (
                "Review account history and future "
                "high-value return requests."
            )
        })


    return recommendations