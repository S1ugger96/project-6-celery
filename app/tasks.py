from celery import Celery
from app.database import save_result
import os
import time

redis_url = os.getenv("REDIS_URL", "redis://redis:6379/0")

celery = Celery("tasks", broker=redis_url, backend=redis_url)

@celery.task
def process_task(message: str):
    time.sleep(2)  # симуляция тяжёлой работы
    result = f"Processed: {message}"
    save_result(message, result)
    return result
