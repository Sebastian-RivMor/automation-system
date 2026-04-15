from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.order import Order
from app.services.order_service import process_order

router = APIRouter()

@router.post("/orders")
def create_order(order: dict):
    db = SessionLocal()

    processed = process_order(order)

    new_order = Order(
        customer_name=processed["customer_name"],
        total=processed["total"],
        priority=processed["priority"]
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "message": "Order saved",
        "order_id": new_order.id,
        "priority": new_order.priority
    }