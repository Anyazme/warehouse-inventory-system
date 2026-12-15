
from app.domain.inventory_task import InventoryTask
from app.infrastructure.ports import (
    InventoryTaskRepository,
    TaskPublisher
)


class InventoryService:
    def __init__(
        self,
        repository: InventoryTaskRepository,
        publisher: TaskPublisher
    ):
        self.repository = repository
        self.publisher = publisher

    def create_task(self, user_id: int, zone_id: int) -> int:
        task = InventoryTask.create(user_id, zone_id)

        task_id = self.repository.save_task(task)

        self.publisher.publish_task(task_id, zone_id)

        return task_id
