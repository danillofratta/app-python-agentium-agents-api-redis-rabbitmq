import asyncio
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from interfaces.websocket import task_ws_controller, task_ws_redis_controller
from interfaces.http import task_controller
from infrastructure.messaging.rabbitmq_consumer import rmq_updates_listener

app = FastAPI(title="Agentium API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_controller.router)

@app.on_event("startup")
async def startup():
    asyncio.create_task(rmq_updates_listener())

@app.websocket("/ws/tasks-socket/{user_id}")
async def socket_handler(ws: WebSocket, user_id: str):
    await task_ws_controller.ws_tasks_socket(ws, user_id)

@app.websocket("/ws/tasks-redis/{user_id}")
async def redis_ws_handler(ws: WebSocket, user_id: str):
    await task_ws_redis_controller.ws_tasks_redis(ws, user_id)    