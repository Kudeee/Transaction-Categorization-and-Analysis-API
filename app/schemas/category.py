from pydantic import BaseModel


class Category(BaseModel):
    name: str
    user_id: int


class CategoryCreate(BaseModel):
    name: str


class CategoryUpdate(CategoryCreate):
    pass
