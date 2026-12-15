
from sqlalchemy.orm import Session

from app.domain.inventory_task import InventoryTask
from app.infrastructure.models import InventoryTaskRecord


class InventoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def save_task(self, task: InventoryTask) -> int:
        record = InventoryTaskRecord(
            created_by=task.created_by,
            zone_id=task.zone_id,
            status=task.status,
            created_at=task.created_at
        )

        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)

        return record.id
