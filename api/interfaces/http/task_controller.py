from fastapi import APIRouter
from pydantic import BaseModel
import aio_pika, json
from application.services.task_service import TaskService
from infrastructure.database.postgres_repository import PostgresRepository
from config.settings import settings

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])
repo = PostgresRepository()
service = TaskService(repo)

class TaskCreate(BaseModel):
    user_id: str
    type: str
    payload: dict

@router.post("")
async def create_task(t: TaskCreate):
    task_id = await service.create_task(t.user_id, t.type)
    msg = {"task_id": task_id, "user_id": t.user_id, "type": t.type, "payload": t.payload}

    conn = await aio_pika.connect_robust(settings.RABBIT_URL)
    ch = await conn.channel()
    exch = await ch.declare_exchange("tasks", aio_pika.ExchangeType.DIRECT)
    await exch.publish(aio_pika.Message(body=json.dumps(msg).encode()), routing_key="task.create")
    await conn.close()

    return {"task_id": task_id, "status": "queued"}
