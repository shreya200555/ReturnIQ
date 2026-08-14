def calculate_impact(
    analysis,
    reduction_percentage=20
):

    total_return_value = float(
        analysis["total_return_value"]
    )

    total_returns = int(
        analysis["total_returns"]
    )

    reduction_percentage = max(
        0,
        min(reduction_percentage, 100)
    )

    estimated_returns_avoided = round(
        total_returns *
        reduction_percentage /
        100
    )

    estimated_value_preserved = round(
        total_return_value *
        reduction_percentage /
        100,
        2
    )

    return {
        "reduction_percentage": reduction_percentage,
        "estimated_returns_avoided": estimated_returns_avoided,
        "estimated_value_preserved": estimated_value_preserved
    }