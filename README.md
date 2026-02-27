# FastAPI Task Management System

This is a simple REST API built with FastAPI.  
It allows users to create, read, update, and delete tasks.  
Tasks are stored in a text file using JSON Lines format.

---

## Project Structure
fastapi-tasks/
│── main.py
│── controllers.py
│── tasks.txt
│── README.md


- `main.py` -> FastAPI routes
- `controllers.py` -> reading and writing to the file
- `tasks.txt` -> stores the tasks
- `README.md` -> explains the project

-

## Installation

Install required packages:


pip install fastapi uvicorn




## Run the Server


uvicorn main:app --reload


If port 8000 is busy:


uvicorn main:app --reload --port 8001


Open in browser:


http://127.0.0.1:8000/docs

or http://127.0.0.1:8001/docs




## Available Endpoints

- GET `/` -> Check if API is running
- GET `/tasks` -> Get all tasks
- GET `/tasks/{id}` -> Get one task
- POST `/tasks` -> Create a new task
- PUT `/tasks/{id}` -> Update a task
- DELETE `/tasks/{id}` -> Delete a task
- DELETE `/tasks` -> Delete all tasks
- GET `/tasks/stats` -> View task statistics
- GET `/tasks?completed=true` -> Filter completed tasks



## Data Storage

Tasks are saved inside `tasks.txt`.  
Each task is stored as one JSON line.

Example:


{"id":1,"title":"Learn FastAPI","description":"Practice","completed":false}


Data remains saved even after restarting the server.



## How It Works

1. Load tasks from file
2. Modify tasks in memory
3. Save tasks back to file
4. Return response to user

No database is used in this project.
