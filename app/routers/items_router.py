from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List
from app.routers import auth_router
from app.routers.auth_router import router
from app.schemas.item_schema import Item, ItemCreate, ItemUpdate
from app.services.item_service import item_service

router = APIRouter(prefix="/items", tags=["Items"])


@router.get("/", response_model=List[Item])
async def read_items(skip: int = 0, limit: int = 100):
    """
    Retrieve items.
    """
    items = await item_service.get_multi(skip=skip, limit=limit)
    return items

@router.post("/", response_model=Item)
async def create_item(item_in: ItemCreate):
    """
    Create new item.
    """
    item = await item_service.create(obj_in=item_in)
    return item

@router.get("/by-id", response_model=Item)
async def read_item(
    id: int = Query(5, description="ID của item cần lấy (mặc định = 5)")
):
    """
    Get item by ID (query parameter)
    """
    item = await item_service.get(id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.put("/{id}", response_model=Item)
async def update_item(id: int, item_in: ItemUpdate):
    """
    Update an item.
    """
    item = await item_service.get(id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item = await item_service.update(id=id, obj_in=item_in)
    return item

@router.delete("/{id}", response_model=Item)
async def delete_item(id: int):
    """
    Delete an item.
    """
    item = await item_service.get(id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item = await item_service.delete(id=id)
    return item
