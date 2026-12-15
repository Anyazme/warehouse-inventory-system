
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class InventoryTask:
    created_by: int
    zone_id: int
    status: str
    created_at: datetime

    @classmethod
    def create(cls, created_by: int, zone_id: int):
        if created_by <= 0:
            raise ValueError("Некорректный идентификатор пользователя")

        if zone_id <= 0:
            raise ValueError("Некорректный идентификатор зоны")

        return cls(
            created_by=created_by,
            zone_id=zone_id,
            status="created",
            created_at=datetime.now(timezone.utc)
        )
