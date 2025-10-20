import asyncpg
from config.settings import settings
from domain.entities.task import Task

class PostgresRepository:
    async def get_tasks_by_user(self, user_id: str):
        conn = await asyncpg.connect(settings.DATABASE_URL)
        rows = await conn.fetch(
            "SELECT user_id, task_id, result, type, status FROM tasks WHERE user_id = $1 ORDER BY created_at",
            user_id,
        )
        await conn.close()
        return [Task(**dict(r)) for r in rows]

    async def save_task(self, task: Task):
        conn = await asyncpg.connect(settings.DATABASE_URL)
        await conn.execute(
            "INSERT INTO tasks(task_id,user_id,type,status) VALUES($1,$2,$3,$4)",
            task.task_id,
            task.user_id,
            task.type,
            task.status,
        )
        await conn.close()
