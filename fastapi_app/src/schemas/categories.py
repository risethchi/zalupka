from datetime import datetime

from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    title: str = Field(max_length=256)
    description: str
    slug: str = Field(
        description=(
            "Идентификатор страницы для URL; разрешены символы латиницы, "
            "цифры, дефис и подчёркивание."
        )
    )
    is_published: bool = Field(
        default=True,
        description="Опубликовано. Снимите галочку, чтобы скрыть публикацию.",
    )


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=256)
    description: str | None = None
    slug: str | None = None
    is_published: bool | None = None


class CategoryInDB(CategoryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

