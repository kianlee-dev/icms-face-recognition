# Intelligent Course Management System (ICMS)

Team project for Introduction to Database Management Systems Course at the University of Hong Kong.

---

## Overview

Built by a team of 5 over about three weeks. The core idea was to replace a standard username/password login with face recognition — point your webcam at the screen and the app recognises you and loads your personal timetable. From there you can see your courses by date, get reminders before class, check course materials and Zoom links, email yourself course info, and view your login history. Everything is backed by a MySQL database with tables for students, courses, enrolment, materials, and login records.

---

## Key Features

- **Face Recognition Login** — authenticates students using OpenCV's LBPH (Local Binary Pattern Histogram) face recogniser trained on a labelled photo dataset. Unrecognised faces are rejected with voice feedback via text-to-speech.
- **Interactive Course Calendar** — PyQt5 calendar widget showing enrolled courses per selected date, with course name, classroom, and time displayed.
- **Real-Time Course Reminders** — background thread checks upcoming courses and pops reminders at 1 hour, 30 min, 15 min, and 5 min before class.
- **Course Detail View** — displays instructor, classroom, Zoom link, teacher messages, and downloadable course materials per course.
- **Automated Email Notifications** — sends course information to the student's registered email address via SMTP using Python's `smtplib`.
- **Login History Audit** — records and displays login date, login time, logout time, and session duration for each student session.
- **Account Signup** — new student registration flow with back-navigation to login screen.

---

## Tech Stack

| Category | Technology |
|---|---|
| Language | Python 3 |
| GUI Framework | PyQt5 (Qt5 via PyQt5 bindings, `.ui` files loaded with `loadUi`) |
| Face Recognition | OpenCV (`cv2`), LBPH Face Recogniser (`cv2.face.LBPHFaceRecognizer`), Haar Cascade classifier |
| Face Model Storage | `train.yml` (trained LBPH model), `labels.pickle` (label-to-name mapping) |
| Database | MySQL (`mysql-connector-python`) |
| Email | Python `smtplib`, `email.mime.multipart`, `email.mime.text` |
| Text-to-Speech | `pyttsx3` |
| Other | `pickle`, `datetime`, `QThread` / `pyqtSignal` for background reminder thread |

---

## Database Schema

Five tables in MySQL (`facerecognition` / `3278project` database):

```
Student       — student_id, name, login_time, login_date, email_address
Course        — course_id, course_name, instructor, classroom, teacher_message,
                course_time, course_date, zoom_link
CourseMaterials — course_id (FK), material_link
LoginHistory  — student_id (FK), login_date, login_time, logout_time
Enroll        — student_id (FK), course_id (FK)
```

SQL source file: `facerecognition.sql`

---

## My Contributions (Kian Lee)

- **Face recognition pipeline** — built the full authentication flow in `faces.py`: camera capture loop, Haar Cascade face detection, LBPH model loading and prediction, confidence thresholding, database lookup on recognised student, login timestamp update, and redirect to welcome screen on successful login. Integrated `pyttsx3` voice feedback for recognised and unrecognised faces.
- **Login page UI** (`main.py`) — designed and implemented the main login window with face recognition button, email/password fields, signup navigation, and window routing to the face recognition flow.
- **Welcome page** (`welcome.py`) — built the post-login landing screen with proceed button routing to the course timetable dashboard.
- **Signup page UI** (`signup.py`) — implemented the account creation screen with back-navigation to the login window.
- **Application navigation flow** — wired the window transitions across login → face recognition → welcome → dashboard and signup → login using PyQt5 window management.

---

## Contributors

**Kian Lee** (@kianlee-dev) — face recognition pipeline, login page, welcome page, signup page, app navigation flow  
**hiraymond** (@hiraymond) — timetable UI, course reminders, calendar logic, course detail  
**Andy-cs** (@Andy-cs) — email notifications, course info display  
**JacksonNgHKU** (@JacksonNgHKU) — login history page  
**khtsoisam** (@khtsoisam) — database schema and SQL setup

---

## How To Run

### Prerequisites

```bash
pip install PyQt5 opencv-contrib-python mysql-connector-python pyttsx3
```

> Note: `opencv-contrib-python` is required (not `opencv-python`) for the LBPH face recogniser module.

### Database Setup

1. Install MySQL and create a database
2. Run the SQL source file to create tables and insert sample data:

```bash
mysql -u root -p < facerecognition.sql
```

3. Update the database credentials in `welcome.py` and `faces.py`:

```python
# In faces.py
myconn = mysql.connector.connect(
    host='localhost',
    user='YOUR_USERNAME',
    password='YOUR_PASSWORD',
    database='facerecognition'
)

# In welcome.py
dbuserinput = 'YOUR_USERNAME'
dbpasswordinput = 'YOUR_PASSWORD'
dbdatabaseinput = '3278project'
```

### Haar Cascade

Download the Haar Cascade frontal face classifier and place it at:

```
haarcascade/haarcascade_frontalface_default.xml
```

Available from the [OpenCV GitHub repository](https://github.com/opencv/opencv/tree/master/data/haarcascades).

### Run the Application

```bash
python main.py
```

This opens the login screen. Click **Face Recognition** to authenticate via webcam, or use **Create new account** to register.

---

## Notes

`train.yml` and `labels.pickle` are excluded from this repo as they contain facial recognition training data. To run the app, train your own model using the face recognition training script. DB credentials are currently hardcoded in `faces.py` and `welcome.py` — swap those out before running. Same goes for the email SMTP credentials in `courseInfo.py`.
