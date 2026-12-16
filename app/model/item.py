from pydantic import BaseModel, Field

class Item(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    price: int = Field(ge=0)
    rate: float = Field(ge=0, le=999.99)
