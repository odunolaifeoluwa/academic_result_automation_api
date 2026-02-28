# 🎓 School Result Automation System (Backend API)

A secure backend API built with FastAPI for managing school academic results with authentication and role-based access control.

## 🚀 Features

- JWT Authentication
- Role-Based Access (Admin, Teacher)
- Secure Password Hashing
- CRUD for Students, Results, Classes
- Protected Routes
- Dockerized Deployment Ready

## 🛠 Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker
- JWT Authentication and Authorisation

## 📂 Project Structure

app/
├── models/
├── routers/
├── dependencies/
├── core/
├── database.py
└── main.py

## 🔐 Authentication

Uses OAuth2 password flow with JWT tokens.

## ▶️ Run Locally

```bash
uvicorn app.main:app --reload
```

## 🐳 Run With Docker

```bash
docker build -t school-backend .
docker run -p 8000:8000 school-backend
```

## 🌍 API Documentation

Swagger UI:

http://localhost:8000/docs

## 📌 Author

Odunola Ifeoluwa
– Backend API Engineer
