import os
from twilio.rest import Client

def send_whatsapp_message(message):
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_whatsapp = os.getenv("WHATSAPP_FROM")
    to_whatsapp = os.getenv("WHATSAPP_TO")

    print("🔍 TWILIO DEBUG")
    print("SID:", account_sid)
    print("FROM:", from_whatsapp)
    print("TO:", to_whatsapp)

    if not all([account_sid, auth_token, from_whatsapp, to_whatsapp]):
        raise Exception("One or more WhatsApp env variables are missing")

    client = Client(account_sid, auth_token)

    msg = client.messages.create(
        body=message,
        from_=from_whatsapp,
        to=to_whatsapp
    )

    return msg.sid
