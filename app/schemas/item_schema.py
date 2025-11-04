from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class ItemBase(BaseModel):
    title: str
    description: Optional[str] = None
    
class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    title: Optional[str] = None
    
class ItemInDB(ItemBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class Item(ItemInDB):
    pass
