from flask import Flask
from config import Config
from database import init_db, create_user

app = Flask(__name__)
app.config.from_object(Config)
init_db(app)

def create_demo_users():
    with app.app_context():
        try:
            # Create demo admin user
            create_user("admin", "admin123", "principal")
            print("✅ Demo admin user created!")
            print("   Username: admin")
            print("   Password: admin123")
            print("   Role: principal")
            
            # Create demo teacher user
            create_user("teacher", "teacher123", "teacher")
            print("\n✅ Demo teacher user created!")
            print("   Username: teacher")
            print("   Password: teacher123")
            print("   Role: teacher")
            
        except Exception as e:
            print(f"Note: {e}")
            print("Users may already exist. You can use the existing credentials.")

if __name__ == "__main__":
    create_demo_users()
