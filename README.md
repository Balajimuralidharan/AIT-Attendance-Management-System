# AIT Attendance Management System

A student attendance management application built with **FastAPI, Python, React, MySQL and LangGraph**, with support for a Windows desktop interface.

## Overview

AIT Attendance Management System helps educational institutions manage student records and attendance through a web-based interface and Windows desktop application.

## Features

- **Student Management** – Create, view, update and manage student records.
- **Attendance Management** – Record and manage student attendance.
- **Admin Authentication** – Secure administrator login and protected application access.
- **AI Attendance Assistant** – Ask attendance-related questions using an AI-powered assistant.
- **Web Interface** – Responsive frontend built with React and Vite.
- **Windows Desktop Application** – Desktop experience powered by pywebview.
- **MySQL Database** – Persistent storage using SQLAlchemy.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, Vite, JavaScript |
| Database | MySQL |
| ORM | SQLAlchemy |
| AI Integration | LangGraph |
| Desktop | pywebview |
| API Documentation | FastAPI / Swagger |

## Project Structure

```text
AIT-Attendance-Management-System/
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   ├── routers/
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── security.py
│   ├── .env.example
│   ├── requirements.txt
│   └── run_api.py
├── frontend/
│   ├── electron/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── desktop/
│   ├── AttendAI.iss
│   ├── run_desktop.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Windows 10 or Windows 11
- Python 3.11+
- Node.js 20+
- MySQL Server 8+
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Balajimuralidharan/AIT-Attendance-Management-System.git
cd AIT-Attendance-Management-System
```

### 2. Configure the MySQL database

Create a database:

```sql
CREATE DATABASE student_attendance
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 3. Configure the backend

```powershell
cd backend

py -3.11 -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

pip install -r requirements.txt

Copy-Item .env.example .env
```

Edit `backend/.env` and configure your local MySQL connection.

Example:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@127.0.0.1:3306/student_attendance
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

Replace `YOUR_PASSWORD` with your local MySQL password.

Start the backend:

```powershell
uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 4. Configure the frontend

Open another terminal:

```powershell
cd frontend

npm install

npm run dev
```

Open the Vite development URL, usually:

http://127.0.0.1:5173

### 5. Windows desktop application

Desktop application and installer configuration are available in the `desktop/` directory. Refer to the included desktop scripts and requirements for the desktop build environment.

## Security Notes

- Never upload `.env` files or database credentials.
- Do not commit API keys, passwords or private student information.
- Use `.env.example` as a configuration template.
- Use your own MySQL database and administrator credentials.

## Project Status

**AIT Attendance Management System – Version 1**

This repository contains the first version of the student attendance management project.

## Author

**Balajimuralidharan**

GitHub: https://github.com/Balajimuralidharan


## Application Screenshots

### Admin Login
![Admin Login](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Student Management
![Student Management](screenshots/student-management.png)

### Attendance Management
![Attendance Management](screenshots/attendance.png)

### Low Attendance Alerts
![Low Attendance Alerts](screenshots/low-attendance.png)

### Reports & Analytics
![Reports and Analytics](screenshots/reports-analytics.png)

### AI Assistant
![AI Assistant](screenshots/ai-assistant.png)
