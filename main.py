from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from controllers import load_tasks, save_tasks, get_next_id, get_task_by_id

app = FastAPI()



# MODELS


class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None



# ROOT CHECK


@app.get("/")
def root():
    return {"message": "Task Management API is running!"}



# GET ALL TASKS + FILTER


@app.get("/tasks")
def get_tasks(completed: Optional[bool] = Query(None)):
    tasks = load_tasks()

    if completed is not None:
        tasks = [task for task in tasks if task["completed"] == completed]

    return tasks



# GET SINGLE TASK


@app.get("/tasks/{task_id}")
def get_single_task(task_id: int):
    return get_task_by_id(task_id)



# CREATE TASK


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    tasks = load_tasks()
    new_task = {
        "id": get_next_id(tasks),
        "title": task.title,
        "description": task.description,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)

    return new_task



# UPDATE TASK


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskCreate):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["description"] = updated_task.description
            save_tasks(tasks)
            return task

    raise HTTPException(status_code=404, detail="Task not found")



# DELETE SINGLE TASK


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    tasks = load_tasks()
    new_tasks = [task for task in tasks if task["id"] != task_id]

    if len(tasks) == len(new_tasks):
        raise HTTPException(status_code=404, detail="Task not found")

    save_tasks(new_tasks)
    return {"message": "Task deleted successfully"}



# DELETE ALL TASKS


@app.delete("/tasks")
def delete_all_tasks():
    save_tasks([])
    return {"message": "All tasks deleted successfully"}



# TASK STATISTICS


@app.get("/tasks/stats")
def task_statistics():
    tasks = load_tasks()

    total = len(tasks)
    completed = len([t for t in tasks if t["completed"]])
    pending = total - completed
    percentage = (completed / total * 100) if total > 0 else 0

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "completion_percentage": round(percentage, 2)
    }
