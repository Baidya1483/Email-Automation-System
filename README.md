# 📬 Automated Email & Reminder System

An industry-grade background automation service built with **FastAPI** and **APScheduler**. This system handles personalized email delivery using asynchronous workers and the **Jinja2** rendering engine.

## 🚀 Features
*   **Asynchronous Mailing**: Non-blocking email dispatch using `aiosmtplib`.
*   **Dynamic Rendering**: Personalized templates via `Jinja2`.
*   **Database Persistence**: SQLite storage for tracking email status and history.
*   **Background Worker**: Automated polling for scheduled tasks.
*   **Health Monitoring**: REST API endpoint to monitor system and DB status.

## 🛠️ Tech Stack
*   **Language**: Python 3.11+
*   **Framework**: FastAPI (Asynchronous API)
*   **Worker**: APScheduler
*   **Database**: SQLAlchemy / SQLite
*   **Rendering**: Jinja2

## 📂 Project Structure
```text
├── db/               # SQLite database files
├── src/
│   ├── mailer.py     # SMTP/Email logic
│   ├── renderer.py   # Template rendering engine
│   └── scheduler.py  # Background worker & FastAPI app
├── main.py           # Entry point
├── .env              # Configuration & Secrets
└── requirements.txt  # Dependencies