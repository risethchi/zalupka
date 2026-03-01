from datetime import datetime

from pydantic import BaseModel, Field


class LocationBase(BaseModel):
    name: str = Field(max_length=256)
    is_published: bool = Field(
        default=True,
        description="Опубликовано. Снимите галочку, чтобы скрыть публикацию.",
    )


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    name: str | None = Field(default=None, max_length=256)
    is_published: bool | None = None


class LocationInDB(LocationBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

