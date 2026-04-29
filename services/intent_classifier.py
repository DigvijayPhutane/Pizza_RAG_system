
def is_order_request(message: str) -> bool:
    order_keywords = [
        "order",
        "buy",
        "purchase",
        "get me",
        "i want",
        "deliver",
        "pizza please"
    ]

    message = message.lower()
    return any(keyword in message for keyword in order_keywords)