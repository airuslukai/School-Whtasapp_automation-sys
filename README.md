# KV Etawah WhatsApp Automation System

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![MongoDB](https://img.shields.io/badge/MongoDB-4.4+-brightgreen.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🏫 About

**KV Etawah WhatsApp Automation System** is a comprehensive school communication platform that automates WhatsApp messaging, attendance tracking, and student data management for Kendriya Vidyalaya Etawah.

Built by **Kushagra Tiwari**, a Class 11th Commerce student at KV Etawah.

## ✨ Features

- 📊 **Attendance Management** - Upload Excel files, auto-calculate percentages
- 📱 **WhatsApp Integration** - Send text, images, PDFs via WhatsApp Business API
- 🤖 **AI-Powered Queries** - Students can query marks, attendance using Google Gemini
- 🎯 **Targeted Messaging** - Send to specific classes or individual students
- 📈 **Analytics Dashboard** - Real-time stats for teachers and principals
- 🏫 **Class Management** - Dynamic class creation and editing
- 🔒 **Secure Authentication** - Role-based access control

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- MongoDB (local or Atlas)
- WhatsApp Business API credentials
- Google Gemini API key

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/kv-etawah-whatsapp-automation.git
cd kv-etawah-whatsapp-automation
```

2. **Install dependencies**
```bash
cd backend
pip install -r requirements.txt
```

3. **Configure environment variables**

Create `backend/.env`:
```env
SECRET_KEY=your_secret_key
MONGO_URI=mongodb://localhost:27017/kv_etawah_db
WHATSAPP_TOKEN=your_whatsapp_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
GOOGLE_API_KEY=your_google_api_key
```

4. **Create admin user**
```bash
python backend/create_demo_user.py
```

5. **Start the server**
```bash
python backend/app.py
```

Visit `http://127.0.0.1:5000` and login with:
- Username: `admin`
- Password: `admin123`

## 📁 Project Structure

```
kv-etawah-whatsapp-automation/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── config.py              # Configuration settings
│   ├── database.py            # MongoDB operations
│   ├── whatsapp_handler.py    # WhatsApp API integration
│   ├── ai_engine.py           # Google Gemini AI integration
│   ├── utils.py               # Utility functions
│   ├── scheduler.py           # Meeting scheduler
│   ├── requirements.txt       # Python dependencies
│   ├── Procfile              # Deployment configuration
│   └── routes/
│       ├── api.py            # API endpoints
│       ├── auth.py           # Authentication routes
│       └── webhook.py        # WhatsApp webhook handler
├── frontend/
│   ├── templates/
│   │   ├── base.html         # Base template
│   │   ├── login.html        # Login page
│   │   ├── dashboard.html    # Teacher dashboard
│   │   └── principal.html    # Principal dashboard
│   └── static/
│       └── style.css         # Stylesheets
├── templates/                 # Excel templates
│   ├── attendance_template.csv
│   ├── marks_template.csv
│   ├── homework_template.csv
│   ├── notice_template.csv
│   ├── competition_template.csv
│   ├── fee_reminder_template.csv
│   ├── library_template.csv
│   └── event_template.csv
├── KV_Etawah_User_Manual.html # Complete user manual
├── Download_Templates.html     # Template download page
└── README.md                   # This file
```

## 📚 Documentation

- **User Manual**: Open `KV_Etawah_User_Manual.html` for complete documentation
- **Templates**: Open `Download_Templates.html` to download Excel templates
- **API Docs**: See `backend/routes/` for API endpoint documentation

## 🎯 Use Cases

### For Teachers
- Upload attendance Excel files
- Send homework assignments
- Share study materials
- Send announcements to classes

### For Principal
- View school-wide analytics
- Send broadcasts to all students
- Manage classes dynamically
- Monitor system usage

### For Students/Parents
- Query attendance via WhatsApp
- Ask about marks and results
- Receive instant notifications
- Get AI-powered responses

## 🛠️ Technology Stack

- **Backend**: Python, Flask
- **Database**: MongoDB
- **APIs**: WhatsApp Business API, Google Gemini AI
- **Frontend**: HTML, CSS, JavaScript
- **Authentication**: Flask-Login
- **Deployment**: Gunicorn, Heroku/Render compatible

## 🚀 Deployment

### Deploy to Render (Free)

1. Push code to GitHub
2. Create account on [render.com](https://render.com)
3. Create new Web Service
4. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Add environment variables
6. Deploy!

See `KV_Etawah_User_Manual.html` for detailed deployment instructions.

## 📸 Screenshots

### Teacher Dashboard
![Teacher Dashboard](screenshots/teacher-dashboard.png)

### Principal Dashboard
![Principal Dashboard](screenshots/principal-dashboard.png)

### Login Page
![Login Page](screenshots/login-page.png)

## 🤝 Contributing

This is a school project, but suggestions and improvements are welcome!

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Developer

**Kushagra Tiwari**  
Class 11th Commerce Student  
Kendriya Vidyalaya Etawah

- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- Email: kushagratiwari@example.com

## 🙏 Acknowledgments

- Kendriya Vidyalaya Etawah for the inspiration
- WhatsApp Business API for messaging capabilities
- Google Gemini AI for intelligent query responses
- MongoDB for reliable data storage

## ⚠️ Important Notes

- This is a demo/educational project
- Replace all API keys before deployment
- Change default passwords immediately
- Configure WhatsApp webhook for production use

## 📞 Support

For questions or issues, please open an issue on GitHub or contact the developer.

---

**Made with ❤️ by Kushagra Tiwari**  
*Automating school communication, one message at a time.*
