from fastapi import FastAPI
from typing import Any

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Welcome to Task Management API",
        "description": "Manage your daily tasks using this API",
        "version": "1.0",
        "status": "Running"
    }


@app.get("/tasks")
def read_tasks()-> dict[str, Any]:
    return {
        "total_tasks": 4,
        "tasks": [
            {
                "id": 1,
                "title": "Learn Python",
                "description": "Study Python fundamentals and practice coding",
                "status": "Completed",
                "priority": "High"
            },
            {
                "id": 2,
                "title": "Learn FastAPI",
                "description": "Build REST APIs using FastAPI",
                "status": "In Progress",
                "priority": "High"
            },
            {
                "id": 3,
                "title": "Build AI Chatbot",
                "description": "Create a chatbot using Gemini API",
                "status": "Pending",
                "priority": "Medium"
            },
            {
                "id": 4,
                "title": "Learn MongoDB",
                "description": "Understand CRUD operations and database integration",
                "status": "Pending",
                "priority": "Low"
            }
        ]
    }


@app.get("/tasks/{task_id}")
def get_task(task_id: int)-> dict[str, Any]:
    return {
        "task_id": task_id,
        "message": f"Fetching details for task {task_id}"
    }


@app.get("/about")
def about()-> dict[str, Any]:
    return {
        "project": "Task Management API",
        "developer": "Prajwal",
        "technology": ["Python", "FastAPI"],
        "purpose": "Practice REST API development"
    }