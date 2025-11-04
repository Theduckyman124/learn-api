from typing import Any, Dict, Generic, List, Optional, Type, TypeVar, Union
from pydantic import BaseModel

ModelType = TypeVar("ModelType")
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)

class BaseService(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """
    Base class for services with basic CRUD operations
    """
    
    def __init__(self):
        pass
        
    async def get(self, id: Any) -> Optional[ModelType]:
        raise NotImplementedError
        
    async def get_multi(
        self, *, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        raise NotImplementedError
        
    async def create(self, *, obj_in: CreateSchemaType) -> ModelType:
        raise NotImplementedError
        
    async def update(
        self, *, id: Any, obj_in: Union[UpdateSchemaType, Dict[str, Any]]
    ) -> ModelType:
        raise NotImplementedError
        
    async def delete(self, *, id: Any) -> ModelType:
        raise NotImplementedError