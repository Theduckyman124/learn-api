from datetime import datetime
from typing import Dict, List, Optional

from app.core.service import BaseService
from app.schemas.item_schema import ItemCreate, ItemUpdate

class ItemService(BaseService[dict, ItemCreate, ItemUpdate]):
    def __init__(self):
        super().__init__()
        self._items: Dict[int, dict] = {}
        self._counter = 0
        
    def get(self, id: int) -> Optional[dict]:
        return self._items.get(id)

    def get_multi(self, *, skip: int = 0, limit: int = 100) -> List[dict]:
        return list(self._items.values())[skip : skip + limit]

    def create(self, *, obj_in: ItemCreate) -> dict:
        self._counter += 1
        item = {
            "id": self._counter,
            **obj_in.model_dump(),
            "created_at": datetime.now(),
            "updated_at": datetime.now(),
        }
        self._items[self._counter] = item
        return item

    def update(self, *, id: int, obj_in: ItemUpdate) -> dict:
        item = self._items[id]
        update_data = obj_in.model_dump(exclude_unset=True)
        for field in update_data:
            if field in item: 
                item[field] = update_data[field]
        item["updated_at"] = datetime.now()
        return item

    def delete(self, *, id: int) -> dict:
        return self._items.pop(id)

item_service = ItemService()
