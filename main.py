from fastapi import FastAPI, HTTPException
from fastapi import Header
from database import init_db, get_connection
from fastapi.responses import HTMLResponse
import bcrypt
from jose import jwt
from datetime import datetime, timedelta
app = FastAPI()

init_db()

@app.get("/")
def root():
    return {"message": "HireMe Vulnerable API"}
@app.get("/home", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>HireMe Vulnerable App</title>
        </head>
        <body>
            <h1>Welcome to HireMe(NOT) Demo App</h1>
            <p>This is a friendly vulnerable App</p>
            <ul>
                <li><a href="/register">Register</a></li>
                <li><a href="/login">Login</a></li>
                <li><a href="/profile-view/1">View Profile (XSS Demo)</a></li>
            </ul>
        </body>
    </html>
    """
@app.post("/register")
def register(username: str, email: str, password: str, bio: str = ""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username, email, password, role, bio) VALUES (?, ?, ?, ?, ?)",
        (username, email, password, "user", bio)
    )

    conn.commit()
    conn.close()

    return {"message": "User registered successfully"}

@app.post("/login")
def login(username: str, password: str):
    conn = get_connection()
    cursor = conn.cursor()

    # THIS IS INTENTIONALLY vulnerable to SQL injection
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Let's create JWT token
    payload = {
        "sub": user["username"],
        "role": user["role"],
        "exp": datetime.utcnow() + timedelta(hours=1)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer"
    }

@app.get("/profile/{user_id}")
def get_profile(user_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, username, email, role, bio FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()

    if user:
        return dict(user)
    else:
        raise HTTPException(status_code=404, detail="User not found")
    #XSS VULN 
@app.get("/profile-view/{user_id}", response_class=HTMLResponse)
def profile_view(user_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT username, bio FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()

    if not user:
        raise HTTPException(status_code=404)

    return f"""
    <html>
        <h1>{user['username']}</h1>
        <p>{user['bio']}</p>
    </html>
    """
@app.get("/admin")
def admin_panel(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    token = authorization.split(" ")[1]

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    if payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    return {"message": "Welcome to admin panel"}
SECRET_KEY = "supersecret123"
ALGORITHM = "HS256"