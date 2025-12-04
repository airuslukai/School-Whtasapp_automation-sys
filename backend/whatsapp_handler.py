import requests
from flask import current_app

def send_message(to, text):
    """
    Send a text message to a WhatsApp user.
    """
    token = current_app.config['WHATSAPP_TOKEN']
    phone_number_id = current_app.config['WHATSAPP_PHONE_NUMBER_ID']
    
    url = f"https://graph.facebook.com/v17.0/{phone_number_id}/messages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": text}
    }
    
    response = requests.post(url, headers=headers, json=data)
    return response.json()

def send_template_message(to, template_name, language_code="en_US", components=None):
    """
    Send a template message.
    """
    token = current_app.config['WHATSAPP_TOKEN']
    phone_number_id = current_app.config['WHATSAPP_PHONE_NUMBER_ID']
    
    url = f"https://graph.facebook.com/v17.0/{phone_number_id}/messages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "template",
        "template": {
            "name": template_name,
            "language": {
                "code": language_code
            }
        }
    }
    
    if components:
        data["template"]["components"] = components
        
    response = requests.post(url, headers=headers, json=data)
    return response.json()

def send_media_message(to, media_type, media_id_or_url, caption=None):
    """
    Send a media message (image, document, etc).
    """
    token = current_app.config['WHATSAPP_TOKEN']
    phone_number_id = current_app.config['WHATSAPP_PHONE_NUMBER_ID']
    
    url = f"https://graph.facebook.com/v17.0/{phone_number_id}/messages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    data = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": media_type,
    }
    
    # Check if it's a URL or ID (simplified check)
    if media_id_or_url.startswith("http"):
        media_object = {"link": media_id_or_url}
    else:
        media_object = {"id": media_id_or_url}
        
    if caption:
        media_object["caption"] = caption
        
    data[media_type] = media_object
    
    response = requests.post(url, headers=headers, json=data)
    return response.json()

def process_webhook(data):
    """
    Process incoming webhook data from WhatsApp.
    """
    # Basic extraction of message details
    try:
        if data.get("object") == "whatsapp_business_account":
            for entry in data.get("entry", []):
                for change in entry.get("changes", []):
                    value = change.get("value", {})
                    if "messages" in value:
                        for message in value["messages"]:
                            sender = message["from"]
                            text = message["text"]["body"]
                            # TODO: Integrate with AI Engine here
                            print(f"Received message from {sender}: {text}")
                            # For now, just echo back
                            # send_message(sender, f"Echo: {text}")
                            return sender, text
    except Exception as e:
        print(f"Error processing webhook: {e}")
    return None, None
