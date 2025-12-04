import google.generativeai as genai
from flask import current_app

def generate_response(query, student_context=None):
    """
    Generate a response using Google Gemini API.
    """
    api_key = current_app.config['GOOGLE_API_KEY']
    if not api_key:
        return "Error: Google API Key not configured."
        
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
    
    system_prompt = """
    You are the 'KV Etawah AI Assistant'. 
    Your goal is to help students with their school-related queries.
    Be polite, encouraging, and helpful.
    """
    
    if student_context:
        system_prompt += f"\nHere is the student's data:\n{student_context}"
        
    full_prompt = f"{system_prompt}\n\nStudent: {query}\nAI:"
    
    try:
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        print(f"Error generating AI response: {e}")
        return "I'm sorry, I'm having trouble processing your request right now."
