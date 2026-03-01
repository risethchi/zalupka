from __future__ import annotations

from typing import List

from fastapi import APIRouter, HTTPException, status

from models import Comment
from schemas.comments import CommentCreate, CommentInDB, CommentUpdate
from storage import comments, get_next_comment_id, posts


router = APIRouter()


@router.get("/", response_model=List[CommentInDB], status_code=status.HTTP_200_OK)
async def list_comments() -> list[CommentInDB]:
    return [CommentInDB.model_validate(obj=comment) for comment in comments.values()]


@router.get(
    "/{comment_id}",
    response_model=CommentInDB,
    status_code=status.HTTP_200_OK,
)
async def get_comment(comment_id: int) -> CommentInDB:
    comment = comments.get(comment_id)
    if not comment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Комментарий с id={comment_id} не найден",
        )
    return CommentInDB.model_validate(obj=comment)


@router.post(
    "/",
    response_model=CommentInDB,
    status_code=status.HTTP_201_CREATED,
)
async def create_comment(payload: CommentCreate) -> CommentInDB:
    if payload.post_id not in posts:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Пост с id={payload.post_id} не найден",
        )

    comment_id = get_next_comment_id()
    comment = Comment(
        id=comment_id,
        text=payload.text,
        post_id=payload.post_id,
        author_login=payload.author_login,
    )
    comments[comment_id] = comment
    return CommentInDB.model_validate(obj=comment)


@router.put(
    "/{comment_id}",
    response_model=CommentInDB,
    status_code=status.HTTP_200_OK,
)
async def update_comment(
    comment_id: int,
    payload: CommentUpdate,
) -> CommentInDB:
    comment = comments.get(comment_id)
    if not comment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Комментарий с id={comment_id} не найден",
        )

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(comment, field, value)

    comments[comment_id] = comment
    return CommentInDB.model_validate(obj=comment)


@router.delete(
    "/{comment_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_comment(comment_id: int) -> None:
    if comment_id not in comments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Комментарий с id={comment_id} не найден",
        )
    del comments[comment_id]

