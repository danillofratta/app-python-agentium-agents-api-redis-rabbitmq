from typing import Dict, Set
from fastapi import WebSocket

class ConnectionManager:
    connections: Dict[str, Set[WebSocket]] = {}

    @classmethod
    def add(cls, user_id: str, websocket: WebSocket):
        cls.connections.setdefault(user_id, set()).add(websocket)

    @classmethod
    def remove(cls, user_id: str, websocket: WebSocket):
        cls.connections[user_id].discard(websocket)

    @classmethod
    async def broadcast(cls, user_id: str, message: dict):
        if user_id not in cls.connections:
            return
        for ws in list(cls.connections[user_id]):
            try:
                await ws.send_json(message)
            except Exception:
                cls.connections[user_id].discard(ws)
