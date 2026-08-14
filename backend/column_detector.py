def detect_columns(df):
    """
    Detect important columns in the uploaded dataset.
    """

    columns = {}

    column_names = [column.lower().strip() for column in df.columns]

    possible_columns = {
        "order_id": ["order_id", "orderid", "order"],
        "product": ["product", "product_name", "item", "item_name"],
        "category": ["category", "product_category"],
        "price": ["price", "amount", "product_price", "order_amount"],
        "return_reason": ["return_reason", "return reason", "reason"],
        "customer_id": ["customer_id", "customerid", "customer"],
        "order_date": ["order_date", "order date", "purchase_date"],
        "return_date": ["return_date", "return date"]
    }

    for standard_name, possible_names in possible_columns.items():

        for index, column in enumerate(column_names):

            if column in possible_names:
                columns[standard_name] = df.columns[index]
                break

    return columns