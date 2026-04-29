from twilio.rest import Client
from config import TWILLIO_ACCOUNT_SID, TWILLIO_AUTH_TOKEN, TWILLIO_WHATSAPP_NUMBER

def send_whatsapp(to, message):
    client = Client(
        TWILLIO_ACCOUNT_SID,
        TWILLIO_AUTH_TOKEN
        )
    
    client.messages.create(
        body=message,
        from_=TWILLIO_WHATSAPP_NUMBER,
        to=f"whatsapp:+91{to}"
    )