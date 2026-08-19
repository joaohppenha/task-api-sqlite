# **Task API - SQLite Edition**

This is a RESTful API built with **FastAPI** to manage tasks, following the "Python Lane" methodology. It demonstrates a complete CRUD (Create, Read, Update, Delete) lifecycle with persistent storage using **SQLite**.

## **🚀 Features**

> * **Create:** Add new tasks with automatic validation using Pydantic.  
> * **Read:** Fetch all tasks or specific tasks by their ID.  
> * **Update:** Modify existing task details (title, completed status).  
> * **Delete:** Remove tasks from the system.  
> * **Persistence:** Data is stored in `tasks.db` using SQLite.  
> * **Error Handling:** Returns appropriate HTTP status codes (404 for not found, 400 for bad requests).

## **🛠 Tech Stack**

> * **Language:** Python 3.x
> * **Framework:** FastAPI  
> * **Database:** SQLite3  
> * **Validation:** Pydantic  
> * **Server:** Uvicorn

## **⚙️ How to Run**

> 1. Clone this repository:  
>    `git clone https://github.com/joaohppenha/task-api-sqlite.git`  
> 2. Install dependencies:  
>    `pip install -r requirements.txt`  
> 3. Run the server:  
>    `uvicorn main:app --reload`  
> 4. Access the Swagger documentation at:  
>    [`http://127.0.0.1:8000/docs`](http://127.0.0.1:8000/docs)

## **`📋 API Endpoints Table`**

| Method | Endpoint | Description | Status Codes |
| :--- | :--- | :--- | :--- |
| **GET** | /tasks | Retrieve all tasks | 200 OK |
| **GET** | /tasks/{id} | Retrieve a specific task by ID | 200 OK, 404 Not Found |
| **POST** | /tasks | Create a new task | 201 Created, 400 Bad Request |
| **PUT** | /tasks/{id} | Update an existing task | 200 OK, 404 Not Found |
| **DELETE** | /tasks/{id} | Delete a task | 204 No Content, 404 Not Found |

## **`💻 Sample POST /tasks Request`**

`POST /tasks HTTP/1.1`  
`Content-Type: application/json`

```json
{
  "title": "Master SQLite with FastAPI",
  "done": false
}

## **📸 Swagger UI Screenshot**

![Swagger UI Screenshot](./swagger-sqlite.png)
