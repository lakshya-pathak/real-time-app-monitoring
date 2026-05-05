from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
import time
import random
import logging

app = FastAPI(title="Monitoring Demo App")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

@app.get("/")
def home():
    logging.info("Home endpoint was called")
    return {
        "message": "Real-Time Monitoring App is running"
    }

@app.get("/health")
def health():
    logging.info("Health check endpoint was called")
    return {
        "status": "healthy"
    }

@app.get("/slow")
def slow_api():
    delay = random.randint(1, 5)
    logging.warning(f"Slow API called. Delay: {delay} seconds")
    time.sleep(delay)
    return {
        "message": "Slow response completed",
        "delay": delay
    }

@app.get("/error")
def error_api():
    logging.error("Error endpoint was called")
    raise HTTPException(status_code=500, detail="This is a sample server error")

Instrumentator().instrument(app).expose(app)    