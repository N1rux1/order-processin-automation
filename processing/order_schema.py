from pydantic import BaseModel, Field

class OrderItem(BaseModel):
    text: str = Field(max_length=200)
    quantity: float = Field(gt=0)
    unit: str = Field(max_length=30)