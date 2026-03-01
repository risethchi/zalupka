from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from schemas.users import User


class PostRequestSchema(BaseModel):
    """
    Схема для тестового POST-эндпойнта из базового примера.
    Оставлена для совместимости с уже существующим API.
    """

    author: User
    text: str = Field(max_length=80)


class PostResponseSchema(BaseModel):
    post_text: str
    author_name: str


class PostBase(BaseModel):
    title: str = Field(max_length=256)
    text: str
    pub_date: datetime
    author_login: str = Field(description="Логин автора публикации")
    location_id: Optional[int] = Field(default=None, description="ID местоположения")
    category_id: Optional[int] = Field(default=None, description="ID категории")
    image: Optional[str] = Field(
        default=None,
        description="Путь к изображению или URL",
    )
    is_published: bool = True


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=256)
    text: Optional[str] = None
    pub_date: Optional[datetime] = None
    location_id: Optional[int] = None
    category_id: Optional[int] = None
    image: Optional[str] = None
    is_published: Optional[bool] = None


class PostInDB(PostBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

