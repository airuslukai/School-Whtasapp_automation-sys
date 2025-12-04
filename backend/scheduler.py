from database import mongo
from bson.objectid import ObjectId

def get_available_slots(teacher_id):
    """Get available meeting slots for a teacher."""
    teacher = mongo.db.teachers.find_one({"_id": ObjectId(teacher_id)})
    if teacher and "slots" in teacher:
        return [slot for slot in teacher["slots"] if not slot["booked"]]
    return []

def book_meeting(student_id, teacher_id, slot_time):
    """Book a meeting slot."""
    # This is a simplified logic. In a real app, you'd handle concurrency.
    result = mongo.db.teachers.update_one(
        {"_id": ObjectId(teacher_id), "slots.time": slot_time, "slots.booked": False},
        {"$set": {"slots.$.booked": True, "slots.$.student_id": student_id}}
    )
    return result.modified_count > 0
