import pandas as pd
from database import update_attendance_percentage, get_student_by_id

def process_attendance_file(file_path):
    """
    Parses the uploaded Excel file and updates student attendance.
    Expected columns: 'Student ID', 'Total Present', 'Total Working Days'
    """
    try:
        df = pd.read_excel(file_path)
        
        results = []
        for index, row in df.iterrows():
            student_id = str(row['Student ID'])
            total_present = row['Total Present']
            total_working_days = row['Total Working Days']
            
            if total_working_days > 0:
                percentage = (total_present / total_working_days) * 100
                percentage = round(percentage, 2)
            else:
                percentage = 0.0
            
            # Update database
            update_attendance_percentage(student_id, percentage)
            
            results.append({
                "student_id": student_id,
                "percentage": percentage,
                "status": "Updated"
            })
            
        return results
    except Exception as e:
        print(f"Error processing attendance file: {e}")
        return None
