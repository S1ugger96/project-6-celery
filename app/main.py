from fastapi import FastAPI
from app.tasks import process_task
from app.database import init_db, save_result
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/task")
async def create_task(data: dict):
    task = process_task.delay(data.get("message", ""))
    return {"task_id": task.id, "status": "queued"}

@app.get("/task/{task_id}")
async def get_task(task_id: str):
    task = process_task.AsyncResult(task_id)
    return {"task_id": task_id, "status": task.status, "result": task.result}

@app.get("/health")
async def health():
    return {"status": "ok"}
