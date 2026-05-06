import uvicorn
import os
from dotenv import load_dotenv
load_dotenv()

from src.scheduler import app, start_scheduler

# Move the scheduler start INSIDE a startup handler
@app.on_event("startup")
async def startup_event():
    print("⏰ Starting background scheduler...")
    start_scheduler()

def run_system():
    print("Initializing Email Automation System...")
    
    # Ensure db folder exists
    if not os.path.exists("db"):
        os.makedirs("db")

    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 8000))
    
    # Start Uvicorn - it will automatically trigger the @app.on_event("startup") above
    uvicorn.run(app, host=host, port=port)

if __name__ == "__main__":
    run_system()