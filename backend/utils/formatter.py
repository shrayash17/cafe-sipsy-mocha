def format_order_message(table, items):
    total = 0
    lines = []

    for item in items:
        item_total = item["price"] * item["qty"]
        total += item_total
        lines.append(
            f'{item["name"]} x{item["qty"]} – ₹{item_total}'
        )

    message = (
        "🧾 *New Order*\n"
        f"Table: {table}\n\n"
        + "\n".join(lines) +
        f"\n\n*Total: ₹{total}*"
    )

    return message
