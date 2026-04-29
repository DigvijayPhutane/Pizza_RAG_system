from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

import os

from chatbot import create_chatbot
from ingest import ingest_document
from services.parser import extract_json
from services.whatsapp import send_whatsapp
from services.intent_classifier import is_order_request
from services.order_manager import OrderManager
from services.session_store import active_orders

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

chatbot = create_chatbot()

UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)


class Query(BaseModel):
    session_id: str
    message: str


@app.get("/")
def home():
    return FileResponse("template/index.html")


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    ingest_document(file_path)

    return {
        "status": "success",
        "filename": file.filename,
        "message": "Document uploaded and indexed successfully."
    }


@app.post("/chat")
async def chat(query: Query):
    session_id = query.session_id
    user_message = query.message.strip()

    # Initialize session
    if session_id not in active_orders:
        active_orders[session_id] = None

    # Start new order
    if is_order_request(user_message) and active_orders[session_id] is None:
        active_orders[session_id] = OrderManager()

        return {
            "response": (
                "🍕 Great choice! I'd be happy to help with your order.\n\n"
                "May I have your name?"
            )
        }

    # Handle ongoing order
    order_manager = active_orders.get(session_id)

    if order_manager:
        response = order_manager.process_message(
        session_id,
        user_message
        )

        # Order completed
        if order_manager.is_confirmed(session_id):
            order = order_manager.get_order(session_id)

            whatsapp_message = f"""
🍕 New Pizza Order!

Customer: {order['customer_name']}
Pizza: {order['pizza_name']}
Size: {order['pizza_size']}
Quantity: {order['quantity']}
Toppings: {', '.join(order.get('toppings', []))}
Address: {order['delivery_address']}
Phone: {order['phone_number']}
"""

            send_whatsapp(
                to=order["phone_number"],
                message=whatsapp_message
            )

            # Clear session
            active_orders[session_id] = None

        return {
            "response": response
        }

    # Normal RAG chat
    result = chatbot.invoke({
        "question": user_message
    })

    answer = result["answer"]

    # Optional: fallback if LLM directly returns JSON
    order = extract_json(answer)

    if order and order.get("status") == "ORDER_CONFIRMED":
        whatsapp_message = f"""
🍕 New Pizza Order!

Customer: {order['customer_name']}
Pizza: {order['pizza_name']}
Size: {order['pizza_size']}
Quantity: {order['quantity']}
Toppings: {', '.join(order.get('toppings', []))}
Address: {order['delivery_address']}
Phone: {order['phone_number']}
"""

        send_whatsapp(
            to=order["phone_number"],
            message=whatsapp_message
        )

    return {
        "response": answer
    }