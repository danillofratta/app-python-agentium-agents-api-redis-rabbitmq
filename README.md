
# 🧠 Agentium

A distributed task orchestration platform built with **FastAPI**, **Redis**, **RabbitMQ**, and **PostgreSQL**, following **DDD** and **Event-Driven** principles.

This project includes:
- **Backend (FastAPI)** with REST and WebSocket endpoints
- **Frontend (Next.js)** for interacting with the system
- **Message broker** with RabbitMQ
- **Cache layer** with Redis
- **Database** with PostgreSQL

---

## 🚀 Features

- Task orchestration and categorization
- Real-time updates via WebSocket (two modes: Redis and Native Socket)
- Event-driven communication with RabbitMQ
- Redis Pub/Sub integration
- DDD folder structure for scalability

---

## 🧩 API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| `POST` | `http://localhost:8000/api/tasks` | Create a new task |
| `GET` | `http://localhost:8000/api/tasks/{id}` | Get task details |
| `WS` | `ws://localhost:8000/ws/tasks-socket/{user_id}` | WebSocket for real-time task updates |
| `WS` | `ws://localhost:8000/ws/tasks-redis/{user_id}` | WebSocket updates using Redis Pub/Sub |
| `WS` | `ws://localhost:8000/ws/updates/{user_id}` | WebSocket for task logs |

---

## 🧠 Frontend URLs

| Page | URL | Description |
|-------|------|-------------|
| Home | `http://localhost:3000/` | Create new tasks |
| Tasks (Redis) | `http://localhost:3000/tasks-redis` | View tasks updated via Redis WebSocket |
| Tasks (Socket) | `http://localhost:3000/tasks-socket` | View tasks updated via direct WebSocket |
| Task Detail | `http://localhost:3000/task/{id}?user={userId}` | Real-time logs of a single task |

---

## 🐳 Running with Docker

### 1️⃣ Start all services

```bash
docker-compose up --build
```

This command will start:
- FastAPI backend (`http://localhost:8000`)
- Next.js frontend (`http://localhost:3000`)
- RabbitMQ management console (`http://localhost:15672`)
- Redis and PostgreSQL containers

### 2️⃣ Stop containers
```bash
docker-compose down
```

---

## 💻 Running locally (without Docker)

### 1️⃣ Backend setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 2️⃣ Frontend setup

```bash
cd frontend
npm install
npm run dev
```

Access frontend at `http://localhost:3000` and backend at `http://localhost:8000`.

---

## ⚙️ Environment Variables

| Variable | Description |
|-----------|-------------|
| `REDIS_URL` | Redis connection string |
| `RABBITMQ_URL` | RabbitMQ connection string |
| `DATABASE_URL` | PostgreSQL connection string |
| `BACKEND_URL` | FastAPI base URL |
| `FRONTEND_URL` | Next.js base URL |

---

## 🧰 Tech Stack

| Layer | Technology |
|--------|-------------|
| Backend | FastAPI, Pydantic, Uvicorn |
| Frontend | Next.js, React |
| Messaging | RabbitMQ |
| Cache | Redis |
| Database | PostgreSQL |
| Architecture | DDD, Event-Driven, Async Tasks |

---

## 📜 License
MIT License © 2025 — Created by Danillo Fratta
