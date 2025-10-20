import json, asyncio
from fastapi import WebSocket, WebSocketDisconnect
from infrastructure.database.postgres_repository import PostgresRepository
from infrastructure.messaging.redis_manager import RedisManager
from infrastructure.websocket.connection_manager import ConnectionManager

repo = PostgresRepository()

async def ws_tasks_socket(websocket: WebSocket, user_id: str):
    await websocket.accept()
    ConnectionManager.add(user_id, websocket)
    initial = await repo.get_tasks_by_user(user_id)
    await websocket.send_json({"type": "initial_list", "tasks": [t.__dict__ for t in initial]})

    try:
        while True:
            try:
                data = await websocket.receive_text()
                message = json.loads(data)
                await ConnectionManager.broadcast(user_id, {"type": "local_message", "data": message})
            except asyncio.TimeoutError:
                await websocket.send_json({"type": "ping"})
    except WebSocketDisconnect:
        ConnectionManager.remove(user_id, websocket)
