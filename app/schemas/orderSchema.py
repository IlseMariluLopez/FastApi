from pydantic import BaseModel, Field, ConfigDict

class OrderBase(BaseModel):
    producto: str = Field(min_length=1, max_length=100)
    cantidad: int = Field(gt=0)
    precio: float = Field(gt=0)


class OrderCreate(OrderBase):
    pass


class OrderResponse(OrderBase):
    model_config = ConfigDict(from_attributes=True)
