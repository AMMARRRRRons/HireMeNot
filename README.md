# HireMe Vulnerable Demo App

## Overview
This is a vulnerable web application built with FastAPI to demonstrate common OWASP Top 10 security issues.  

By going beyon academic requirements, this is intended as a learning/demo project for web security, privilege escalation, and secure coding concepts 

---

## Quick glance at the features
- User registration and login  
- JWT-based authentication with hardcoded secret (vulnerable)  
- Admin panel demonstrating privilege escalation  
- Profile pages vulnerable to IDOR and XSS  
- SQL injection vulnerability in login (for demonstration)  
- Simple HTML landing page (`/home`)  

---

## Technology Stack
- Backend: Python 3 + FastAPI  
- Database: SQLite (lightweight for demo)  
- Authentication: JWT (vulnerable for learning purposes)  
- Frontend: Minimal HTML (landing page & profile view)  

---

## Endpoints
- `/home` — Landing page with links  
- `/register` — Register new users  
- `/login` — Login (JWT returned)  
- `/profile/{user_id}` — JSON user profile (vulnerable to IDOR)  
- `/profile-view/{user_id}` — HTML profile page (vulnerable to XSS)  
- `/admin` — Admin panel (JWT privilege escalation demo)  

---

## Security Notes
This app is intentionally insecure for learning purposes:  
- SQL Injection  
- IDOR  
- XSS  
- Hardcoded JWT secret  
- Broken access control  

---

## Learning Outcomes
- Understand and exploit OWASP Top 10 vulnerabilities & learn how to fix common web security issues  

---

## How to Run
1. Clone the repository  
2. Create a virtual environment & install requirements:  
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
3. How to run the app ? with a simple:
    ```bash
    uvicorn main:app --reload
4. Then just open your browser 
    http://127.0.0.1:8000/home
