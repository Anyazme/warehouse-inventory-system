
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.application.inventory_service import InventoryService
from app.infrastructure.database import SessionLocal
from app.infrastructure.inventory_repository import InventoryRepository
from app.infrastructure.message_broker_adapter import MessageBrokerAdapter


router = APIRouter()


class CreateTaskRequest(BaseModel):
    user_id: int = Field(gt=0)
    zone_id: int = Field(gt=0)


class CreateTaskResponse(BaseModel):
    task_id: int
    status: str


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_inventory_service(
    db: Session = Depends(get_db)
) -> InventoryService:
    return InventoryService(
        repository=InventoryRepository(db),
        publisher=MessageBrokerAdapter()
    )


@router.post(
    "/inventory/tasks",
    response_model=CreateTaskResponse,
    status_code=201
)
def create_inventory_task(
    request: CreateTaskRequest,
    service: InventoryService = Depends(get_inventory_service)
):
    try:
        task_id = service.create_task(
            request.user_id,
            request.zone_id
        )

        return CreateTaskResponse(
            task_id=task_id,
            status="created"
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Не удалось сохранить или отправить задание"
        )
