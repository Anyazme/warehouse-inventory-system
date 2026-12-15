
from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database import Base


class InventoryTaskRecord(Base):
    __tablename__ = "inventory_tasks"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )
    created_by: Mapped[int] = mapped_column(
        Integer, nullable=False
    )
    zone_id: Mapped[int] = mapped_column(
        Integer, nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(30), nullable=False
    )
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
