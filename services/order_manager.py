REQUIRED_FIELDS = [
    "customer_name",
    "pizza_name",
    "pizza_size",
    "quantity",
    "toppings",
    "delivery_address",
    "phone_number"
]


class OrderManager:
    def __init__(self):
        self.sessions = {}

    def get_session(self, session_id):
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "order": {},
                "awaiting_confirmation": False,
                "confirmed": False
            }
        return self.sessions[session_id]

    def get_order(self, session_id):
        return self.get_session(session_id)["order"]

    def update(self, session_id, field, value):
        order = self.get_order(session_id)
        order[field] = value

    def missing_fields(self, session_id):
        order = self.get_order(session_id)

        return [
            field
            for field in REQUIRED_FIELDS
            if field not in order
        ]

    def next_question(self, session_id):
        missing = self.missing_fields(session_id)

        if not missing:
            return None

        questions = {
            "customer_name": "May I have your name?",
            "pizza_name": "Which pizza would you like to order?",
            "pizza_size": "What size would you prefer: Small, Medium, or Large?",
            "quantity": "How many would you like?",
            "toppings": "What toppings would you like? (comma-separated, or 'none')",
            "delivery_address": "What's your delivery address?",
            "phone_number": "What's your phone number?"
        }

        return questions[missing[0]]

    def process_message(self, session_id, message):
        session = self.get_session(session_id)
        order = session["order"]

        # Final confirmation stage
        if session["awaiting_confirmation"]:
            if message.lower() in ["yes", "y", "confirm"]:
                session["confirmed"] = True
                return (
                    "🎉 Your order has been confirmed!\n\n"
                    "Thank you for ordering with us. Your pizza will be delivered soon! 🍕"
                )
            else:
                self.clear_session(session_id)
                return "Order cancelled. If you'd like, you can start a new order anytime."

        # Fill next missing field
        missing = self.missing_fields(session_id)

        if missing:
            current_field = missing[0]

            if current_field == "quantity":
                try:
                    order[current_field] = int(message)
                except ValueError:
                    return "Please enter a valid number for quantity."
            elif current_field == "toppings":
                if message.lower() == "none":
                    order[current_field] = []
                else:
                    order[current_field] = [t.strip() for t in message.split(",")]
            else:
                order[current_field] = message

        # Ask next missing field
        missing = self.missing_fields(session_id)

        if missing:
            return self.next_question(session_id)

        # Ask for final confirmation
        session["awaiting_confirmation"] = True

        toppings = ", ".join(order.get("toppings", [])) or "None"

        return f"""
📋 Order Summary

Name: {order['customer_name']}
Pizza: {order['pizza_name']}
Size: {order['pizza_size']}
Quantity: {order['quantity']}
Toppings: {toppings}
Address: {order['delivery_address']}
Phone: {order['phone_number']}

Reply YES to confirm your order.
"""

    def is_complete(self, session_id):
        return len(self.missing_fields(session_id)) == 0

    def is_confirmed(self, session_id):
        return self.get_session(session_id)["confirmed"]

    def clear_session(self, session_id):
        if session_id in self.sessions:
            del self.sessions[session_id]