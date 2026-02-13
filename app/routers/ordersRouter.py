from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas.orderSchema import OrderCreate, OrderResponse
from app.models.orderModel import Order
from app.database import get_db
from app.dependencies.authDependencie import verificar_token

router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
    dependencies=[Depends(verificar_token)],  #
)


# CREATE
@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    new_order = Order(**order.model_dump())
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


# GET ALL
@router.get("/", response_model=List[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()


# GET ONE
@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order no encontrada")

    return order


# UPDATE
@router.put("/{order_id}", response_model=OrderResponse)
def update_order(order_id: int, data: OrderCreate, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order no encontrada")

    for key, value in data.model_dump().items():
        setattr(order, key, value)

    db.commit()
    db.refresh(order)
    return order


# DELETE
@router.delete("/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order no encontrada")

    db.delete(order)
    db.commit()

    return {"message": "Order eliminada correctamente"}
