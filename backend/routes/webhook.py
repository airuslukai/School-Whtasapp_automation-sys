from flask import Blueprint, request, jsonify, current_app
from whatsapp_handler import process_webhook, send_message

webhook_bp = Blueprint('webhook', __name__)

@webhook_bp.route('/webhook', methods=['GET', 'POST'])
def webhook():
    if request.method == 'GET':
        # Verification verification
        mode = request.args.get('hub.mode')
        token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')
        
        if mode and token:
            if mode == 'subscribe' and token == 'my_verify_token': # TODO: Move to config
                return challenge, 200
            else:
                return 'Forbidden', 403
    
    elif request.method == 'POST':
        data = request.json
        sender, text = process_webhook(data)
        if sender and text:
             # Get student context (optional)
             # student = get_student_by_phone(sender)
             # context = str(student) if student else None
             
             from ai_engine import generate_response
             response = generate_response(text) # Pass context if available
             send_message(sender, response)
             
        return jsonify({'status': 'success'}), 200
