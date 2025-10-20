import uuid
from typing import List
from domain.entities.task import Task
from infrastructure.database.postgres_repository import PostgresRepository

class TaskService:
    def __init__(self, repository: PostgresRepository):
        self.repository = repository

    async def create_task(self, user_id: str, type_: str) -> str:
        task_id = str(uuid.uuid4())
        await self.repository.save_task(Task(task_id, user_id, type_, "queued"))
        return task_id

    async def get_tasks_by_user(self, user_id: str) -> List[Task]:
        return await self.repository.get_tasks_by_user(user_id)
