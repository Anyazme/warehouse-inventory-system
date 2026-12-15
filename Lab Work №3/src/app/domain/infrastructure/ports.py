
from typing import Protocol
from app.domain.inventory_task import InventoryTask


class InventoryTaskRepository(Protocol):
    def save_task(self, task: InventoryTask) -> int:
        ...


class TaskPublisher(Protocol):
    def publish_task(self, task_id: int, zone_id: int) -> None:
        ...
