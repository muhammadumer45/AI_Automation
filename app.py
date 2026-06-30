from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

from services.groq import generate_content
from services.image import generate_image
from services.email import send_approval_email
from services.linkdin import post_to_linkedin

app = FastAPI()

DB_NAME = "database.db"


# ---------------- DB INIT ----------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            content TEXT,
            image TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()


init_db()


# ---------------- REQUEST MODEL ----------------
class CreatePost(BaseModel):
    topic: str
    email: str


# ---------------- HOME ----------------
@app.get("/")
def home():
    return {
        "message": "AI Automation Backend is Running 🚀",
        "docs": "/docs",
        "routes": ["/create", "/approve/{id}", "/decline/{id}"]
    }


# ---------------- CREATE POST ----------------
@app.post("/create")
def create_post(data: CreatePost):
    topic = data.topic
    email = data.email

    content = generate_content(topic)
    image = generate_image(topic)

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        INSERT INTO posts(topic, content, image, status)
        VALUES (?, ?, ?, ?)
    """, (topic, content, image, "pending"))

    post_id = c.lastrowid
    conn.commit()
    conn.close()

    send_approval_email(email, post_id, content, image)

    return {
        "message": "Approval email sent",
        "post_id": post_id
    }


# ---------------- APPROVE ----------------
@app.get("/approve/{post_id}")
def approve(post_id: int):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("SELECT content, image FROM posts WHERE id=?", (post_id,))
    post = c.fetchone()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    post_to_linkedin(post[0], post[1])

    c.execute("UPDATE posts SET status='posted' WHERE id=?", (post_id,))
    conn.commit()
    conn.close()

    return {"message": "Posted on LinkedIn!"}


# ---------------- DECLINE ----------------
@app.get("/decline/{post_id}")
def decline(post_id: int):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("SELECT topic FROM posts WHERE id=?", (post_id,))
    row = c.fetchone()

    if not row:
        raise HTTPException(status_code=404, detail="Post not found")

    topic = row[0]

    new_content = generate_content(topic)
    new_image = generate_image(topic)

    c.execute("""
        UPDATE posts
        SET content=?, image=?, status='regenerated'
        WHERE id=?
    """, (new_content, new_image, post_id))

    conn.commit()
    conn.close()

    return {"message": "Regenerated successfully"}


# ---------------- RUN ----------------
# run command: uvicorn app:app --reload
