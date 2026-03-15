def map_schema(row):

    mapped_data = {
        "customer_id": row.get("customer_id"),
        "name": row.get("name"),
        "email": row.get("email"),
        "subscription": row.get("subscription"),
        "amount": row.get("amount")
    }

    return mapped_data