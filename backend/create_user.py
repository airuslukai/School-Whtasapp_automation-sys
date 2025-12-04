from flask import Flask
from config import Config
from database import init_db, create_user

app = Flask(__name__)
app.config.from_object(Config)
init_db(app)

def create_initial_user():
    with app.app_context():
        username = input("Enter username: ")
        password = input("Enter password: ")
        role = input("Enter role (teacher/principal): ")
        
        try:
            create_user(username, password, role)
            print(f"User '{username}' created successfully!")
        except Exception as e:
            print(f"Error creating user: {e}")

if __name__ == "__main__":
    create_initial_user()
