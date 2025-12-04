import os
from flask import Blueprint, request, jsonify, current_app
from utils import process_attendance_file
from werkzeug.utils import secure_filename
from flask_login import login_required

api_bp = Blueprint('api', __name__)

ALLOWED_EXTENSIONS = {'xlsx', 'xls'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@api_bp.route('/upload/attendance', methods=['POST'])
@login_required
def upload_attendance():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        upload_folder = os.path.join(current_app.root_path, 'uploads')
        if not os.path.exists(upload_folder):
            os.makedirs(upload_folder)
            
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        
        # Process the file
        results = process_attendance_file(file_path)
        
        if results:
            return jsonify({'message': 'File processed successfully', 'data': results}), 200
        else:
            return jsonify({'error': 'Error processing file'}), 500
            
    return jsonify({'error': 'Invalid file type'}), 400

@api_bp.route('/stats', methods=['GET'])
@login_required
def get_stats():
    from database import get_system_stats
    stats = get_system_stats()
    return jsonify(stats), 200

@api_bp.route('/broadcast', methods=['POST'])
@login_required
def broadcast_message():
    data = request.json
    message_type = data.get('type', 'text')
    # In a real app, you'd fetch all student numbers from DB
    # For demo, we'll just take a 'to' field or use a dummy list
    recipients = data.get('recipients', []) 
    
    from whatsapp_handler import send_message, send_template_message, send_media_message
    
    results = []
    for recipient in recipients:
        try:
            if message_type == 'text':
                res = send_message(recipient, data.get('text'))
            elif message_type == 'template':
                res = send_template_message(recipient, data.get('template_name'), data.get('language', 'en_US'))
            elif message_type == 'media':
                res = send_media_message(recipient, data.get('media_type'), data.get('media_url'), data.get('caption'))
            results.append({"recipient": recipient, "status": "sent", "response": res})
        except Exception as e:
            results.append({"recipient": recipient, "status": "failed", "error": str(e)})
            
    return jsonify({"results": results}), 200
