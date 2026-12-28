
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Task Management API",
    description="A REST API for managing tasks",
    version="1.0.0"
)

# Temporary in-memory storage
tasks = {}
next_id = 1


class TaskCreate(BaseModel):
    title: str
    description: str
    completed: bool = False


class TaskUpdate(BaseModel):
    title: str
    description: str
    completed: bool


@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    global next_id

    task_id = next_id
    next_id += 1

    tasks[task_id] = {
        "id": task_id,
        **task.model_dump()
    }

    return tasks[task_id]


@app.get("/tasks")
def get_tasks():
    return list(tasks.values())


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    return tasks[task_id]


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    tasks[task_id].update(task.model_dump())

    return tasks[task_id]


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    deleted_task = tasks.pop(task_id)

    return {
        "message": "Task deleted successfully",
        "task": deleted_task
    }
