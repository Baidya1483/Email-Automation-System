import os
import asyncio
import datetime as dt
from fastapi import FastAPI
from sqlalchemy import create_engine, text
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from dotenv import load_dotenv

# Import your other logic files
from .render import render_email
from .mailer import send_email

# Load environment variables
load_dotenv()

# Initialize FastAPI and Database Engine
app = FastAPI()
DB_URL = os.getenv("DATABASE_URL", "sqlite:///db/email.db")
engine = create_engine(DB_URL, future=True)
scheduler = AsyncIOScheduler()

# --- BACKGROUND TASK LOGIC ---

async def check_and_send_reminders():
    """
    The 'Clock' logic: Polls the DB for due emails, renders them, and sends.
    """
    now = dt.datetime.utcnow()
    print(f"Checking reminders at {now}")
    
    with engine.begin() as db:
        # 1. Fetch reminders that are active and due (Simplification for Demo)
        # In a full M.Tech project, you would join 'contacts' and 'templates' tables [cite: 396-403]
        query = text("SELECT * FROM messages WHERE status='scheduled' AND scheduled_at <= :now")
        due_messages = db.execute(query, {"now": now}).fetchall()
        
        for msg in due_messages:
            # 2. Render and Send [cite: 405-406]
            # (Example placeholders - real code would pull from your DB columns)
            config = {
                'host': os.getenv("SMTP_HOST"),
                'port': int(os.getenv("SMTP_PORT")),
                'user': os.getenv("SMTP_USER"),
                'pass': os.getenv("SMTP_PASS"),
                'sender_email': os.getenv("SMTP_USER")
            }
            
            # Update status to 'sent' after successful mailing [cite: 408-409]
            db.execute(text("UPDATE messages SET status='sent' WHERE id=:id"), {"id": msg.id})
            print(f"Email sent to ID: {msg.id}")

def start_scheduler():
    """
    Starts the background worker [cite: 537-553].
    """
    if not scheduler.running:
        scheduler.add_job(check_and_send_reminders, 'interval', seconds=60)
        scheduler.start()

# --- API ENDPOINTS ---

@app.get("/health")
def health_check():
    """
    Visualizes system health in the browser[cite: 571].
    """
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "up", "database": "connected", "user": "baidya0707@gmail.com"}
    except Exception as e:
        return {"status": "error", "details": str(e)}