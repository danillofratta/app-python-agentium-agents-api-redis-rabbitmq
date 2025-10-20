from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    task_id: str
    user_id: str
    type: str
    status: str
    result: Optional[str] = None
