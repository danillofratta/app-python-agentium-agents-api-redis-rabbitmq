import json
from fastapi import WebSocket, WebSocketDisconnect
from infrastructure.messaging.redis_manager import RedisManager
from infrastructure.websocket.connection_manager import ConnectionManager
from infrastructure.database.postgres_repository import PostgresRepository

repo = PostgresRepository()

async def ws_tasks_redis(websocket: WebSocket, user_id: str):
    await websocket.accept()
    ConnectionManager.add(user_id, websocket)

    # envia lista inicial
    initial = await repo.get_tasks_by_user(user_id)
    await websocket.send_json({
        'type': 'initial_list',
        'tasks': [t.__dict__ for t in initial]
    })

    # conecta ao Redis
    redis_conn = await RedisManager.get_client()
    pubsub = redis_conn.pubsub()
    await pubsub.subscribe(f"user_updates:{user_id}", "user_updates:all")

    try:
        async for message in pubsub.listen():
            if message is None:
                continue
            if message.get('type') != 'message':
                continue
            data_str = message.get('data')
            try:
                data = json.loads(data_str)
            except Exception:
                data = {'raw': data_str}
            await websocket.send_json({'type': 'update', 'task': data})
    except WebSocketDisconnect:
        pass
    finally:
        await pubsub.unsubscribe(f"user_updates:{user_id}", "user_updates:all")
        await pubsub.close()
        ConnectionManager.remove(user_id, websocket)
