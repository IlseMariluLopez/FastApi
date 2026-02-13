from pydantic import BaseModel

class OrderBase(BaseModel):
    producto: str
    cantidad: int
    precio: float

class OrderCreate(OrderBase):
    pass

class OrderResponse(OrderBase):
    id: int

    class Config:
        from_attributes = True
