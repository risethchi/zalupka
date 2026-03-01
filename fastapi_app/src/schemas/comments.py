from datetime import datetime

from pydantic import BaseModel


class CommentBase(BaseModel):
    text: str
    post_id: int
    author_login: str


class CommentCreate(CommentBase):
    pass


class CommentUpdate(BaseModel):
    text: str | None = None


class CommentInDB(CommentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

