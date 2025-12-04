from flask_pymongo import PyMongo
from bson.objectid import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

mongo = PyMongo()

def init_db(app):
    mongo.init_app(app)

# --- Helper Functions ---

def get_student_by_phone(phone_number):
    """Find a student by their registered phone number."""
    return mongo.db.students.find_one({"phone": phone_number})

def get_student_by_id(student_id):
    """Find a student by their ID."""
    return mongo.db.students.find_one({"_id": ObjectId(student_id)})

def update_attendance_percentage(student_id, percentage):
    """Update the attendance percentage for a student."""
    return mongo.db.students.update_one(
        {"_id": ObjectId(student_id)},
        {"$set": {"attendance_percentage": percentage}}
    )

def log_message(sender, receiver, text, msg_type="text"):
    """Log a message to the database."""
    mongo.db.messages.insert_one({
        "from": sender,
        "to": receiver,
        "text": text,
        "type": msg_type,
        "timestamp": datetime.utcnow()
    })

def create_student(data):
    """Create a new student record."""
    return mongo.db.students.insert_one(data)

def update_student_marks(student_id, exam_name, marks_data):
    """Update student marks for a specific exam."""
    return mongo.db.students.update_one(
        {"_id": ObjectId(student_id)},
        {"$set": {f"marks.{exam_name}": marks_data}}
    )

def get_student_profile(phone_number):
    """Get full student profile including attendance and marks."""
    return mongo.db.students.find_one({"phone": phone_number})

def get_system_stats():
    """Get aggregated system statistics for the principal."""
    total_students = mongo.db.students.count_documents({})
    total_messages = mongo.db.messages.count_documents({})
    
    # Calculate average attendance
    pipeline = [
        {"$group": {"_id": None, "avg_attendance": {"$avg": "$attendance_percentage"}}}
    ]
    result = list(mongo.db.students.aggregate(pipeline))
    avg_attendance = result[0]['avg_attendance'] if result else 0
    
    return {
        "total_students": total_students,
        "total_messages": total_messages,
        "avg_attendance": round(avg_attendance, 2)
    }

# --- Auth Functions ---

class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data['_id'])
        self.username = user_data['username']
        self.role = user_data.get('role', 'teacher')

def create_user(username, password, role='teacher'):
    """Create a new user with hashed password."""
    password_hash = generate_password_hash(password)
    return mongo.db.users.insert_one({
        "username": username,
        "password_hash": password_hash,
        "role": role
    })

def get_user_by_username(username):
    """Get user by username."""
    return mongo.db.users.find_one({"username": username})

def get_user_by_id(user_id):
    """Get user by ID (for Flask-Login)."""
    user_data = mongo.db.users.find_one({"_id": ObjectId(user_id)})
    if user_data:
        return User(user_data)
    return None


