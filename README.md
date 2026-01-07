# FastAPI Movie Management API

A production-ready backend API built using FastAPI, MongoDB, and JWT authentication.

---

## Features

- User Signup & Login
- JWT Authentication
- Role-Based Access Control (Admin/User)
- Secure Password Hashing (bcrypt)
- Movie CRUD APIs
- Filtering, Searching & Pagination
- MongoDB Integration
- Protected Routes using JWT

---

## Tech Stack

- FastAPI
- MongoDB (PyMongo)
- JWT (python-jose)
- Passlib (bcrypt)
- Python 3.10

---

## Authentication Flow

1. User signs up
2. User logs in and receives JWT
3. JWT is sent in `Authorization: Bearer <token>`
4. Protected routes validate token
5. Admin-only routes restrict access

---

## API Endpoints

### Auth
- `POST /signup`
- `POST /login`

### Movies (JWT Required)
- `GET /movies`
- `POST /movies`
- `PUT /movies/{id}`
- `DELETE /movies/{id}` (Admin only)

---

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
