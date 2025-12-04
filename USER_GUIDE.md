# User Guide - KV Etawah WhatsApp Automation System

## 📖 Table of Contents

1. [Getting Started](#getting-started)
2. [Teacher Guide](#teacher-guide)
3. [Principal Guide](#principal-guide)
4. [Features](#features)
5. [FAQ](#faq)

---

## Getting Started

### First Time Login

1. Open your browser and go to: `http://127.0.0.1:5000`
2. You'll see the login page
3. Enter your credentials (provided by the principal)
4. Click "Login"

**Default Demo Credentials:**
- Username: `admin`
- Password: `admin123`

⚠️ **Important:** Change your password after first login!

---

## Teacher Guide

### Dashboard Overview

When you login as a teacher, you'll see:
- **My Students**: Total students in your classes
- **Avg. Attendance**: Overall attendance percentage
- **Messages Sent**: Total messages you've sent

### How to Upload Attendance

1. **Select Your Class** from the dropdown
2. **Choose Content Type**: Select "📊 Attendance"
3. **Select File**: Click "Select File" and choose your Excel file
4. **Add Message** (optional): Type a message for parents
5. **Enable WhatsApp**: Check "Send to students via WhatsApp"
6. **Click "Upload & Send"**

**Excel Format Required:**
- Student Name
- Roll No
- Class
- Total Days
- Present
- Absent (optional)

💡 **Tip:** Download the attendance template from the system!

### How to Send Messages

1. **Select Message Type**:
   - 📣 Announcement
   - ⏰ Reminder
   - 📝 Homework Reminder
   - 👥 Meeting/PTM Notice

2. **Type Your Message**

3. **Choose Recipients**:
   - Selected Class Only
   - All My Classes
   - Individual Student (enter phone number)

4. **Click "Send Message"**

### Upload Types Available

| Type | Purpose | File Format |
|------|---------|-------------|
| 📊 Attendance | Daily/monthly attendance | .xlsx, .xls |
| 📝 Homework | Assignments | .pdf, .jpg, .doc |
| 📄 Notice | Circulars | .pdf, .jpg |
| 🎯 Marks | Test results | .xlsx, .pdf |
| 📚 Study Material | Notes, references | .pdf, .doc |
| 🏆 Competition | Competition info | .pdf, .jpg |

---

## Principal Guide

### Dashboard Overview

As a principal, you have access to:
- **System-Wide Statistics**
- **Broadcast Messaging**
- **Class Management**
- **Teacher Management**

### How to Send Broadcasts

1. **Choose Message Type**:
   - 📝 Text Message
   - 📋 Template Message
   - 📎 Media Message

2. **Enter Content**:
   - For text: Type your message
   - For template: Enter template name
   - For media: Enter URL and caption

3. **Enter Test Recipient** (phone number)

4. **Click "Send Broadcast"**

### How to Manage Classes

**Add New Class:**
1. Go to "Class Management" section
2. Enter Class Name (e.g., "8A")
3. Enter Number of Students
4. Click "Add Class"

**Edit Class:**
1. Find the class in the list
2. Click "✏️ Edit"
3. Update details
4. Click "Save Changes"

**Delete Class:**
1. Click "🗑️ Delete" on any class
2. Confirm deletion

---

## Features

### 📊 Attendance System

**How It Works:**
1. Teacher uploads Excel file
2. System calculates attendance %
3. Database is updated
4. Parents receive WhatsApp notification

**Auto-Calculation:**
```
Attendance % = (Present Days / Total Days) × 100
```

### 🤖 AI Query Engine

Students/parents can send WhatsApp messages:

**Example Queries:**
- "What is my attendance?"
- "What are my marks in Math?"
- "When is the next PTM?"

The AI responds with personalized data!

### 📱 WhatsApp Integration

**Supported Message Types:**
- Text messages
- Images (JPG, PNG)
- Documents (PDF)
- Excel files
- Pre-approved templates

---

## FAQ

### Q: How do I change my password?
**A:** Currently, contact the principal to reset your password. (Feature coming soon!)

### Q: What if the file upload fails?
**A:** Check:
- File size is under 5MB
- File format is correct (.xlsx, .pdf, etc.)
- Column names match the template

### Q: Can I send messages to individual students?
**A:** Yes! Select "Individual Student" and enter their phone number.

### Q: What phone number format should I use?
**A:** Use format: `91XXXXXXXXXX` (country code + 10 digits)
- ✅ Correct: `919876543210`
- ❌ Wrong: `9876543210` (missing country code)

### Q: How do I download templates?
**A:** Open `Download_Templates.html` in your browser and click download buttons.

### Q: What if WhatsApp messages aren't sending?
**A:** Contact the system administrator. This usually means:
- API token expired
- Webhook not configured
- Internet connection issue

### Q: Can I schedule messages for later?
**A:** Not yet, but this feature is planned for future updates!

### Q: How do I view sent message history?
**A:** Check the "Recent Activity" section on your dashboard.

---

## 🆘 Need Help?

- **User Manual**: Open `KV_Etawah_User_Manual.html`
- **Templates**: Open `Download_Templates.html`
- **Contact**: Email the developer or school IT department

---

## 📝 Quick Tips

1. **Always download templates** before creating Excel files
2. **Don't change column names** in templates
3. **Check file size** before uploading (max 5MB)
4. **Use correct phone format** (91XXXXXXXXXX)
5. **Test with one student** before broadcasting to all

---

**Made by Kushagra Tiwari**  
Class 11th Commerce, KV Etawah
