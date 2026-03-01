from __future__ import annotations

from typing import List

from fastapi import APIRouter, HTTPException, status

from models import Post
from schemas.posts import PostCreate, PostInDB, PostUpdate
from storage import get_next_post_id, post_manager, posts, categories, locations


router = APIRouter()


@router.get("/", response_model=List[PostInDB], status_code=status.HTTP_200_OK)
async def list_posts(published_only: bool | None = None) -> list[PostInDB]:
   
    if published_only:
        data = post_manager.published()
    else:
        data = post_manager.all()

    return [PostInDB.model_validate(obj=post) for post in data]


@router.get("/{post_id}", response_model=PostInDB, status_code=status.HTTP_200_OK)
async def get_post(post_id: int) -> PostInDB:
    post = posts.get(post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пост с id={post_id} не найден",
        )
    return PostInDB.model_validate(obj=post)


@router.post("/", response_model=PostInDB, status_code=status.HTTP_201_CREATED)
async def create_post(payload: PostCreate) -> PostInDB:
    if payload.category_id is not None and payload.category_id not in categories:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Категория с id={payload.category_id} не найдена",
        )
    if payload.location_id is not None and payload.location_id not in locations:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Местоположение с id={payload.location_id} не найдено",
        )

    post_id = get_next_post_id()
    post = Post(
        id=post_id,
        title=payload.title,
        text=payload.text,
        pub_date=payload.pub_date,
        author_login=payload.author_login,
        location_id=payload.location_id,
        category_id=payload.category_id,
        image=payload.image,
        is_published=payload.is_published,
    )
    posts[post_id] = post

    return PostInDB.model_validate(obj=post)


@router.put("/{post_id}", response_model=PostInDB, status_code=status.HTTP_200_OK)
async def update_post(post_id: int, payload: PostUpdate) -> PostInDB:
    post = posts.get(post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пост с id={post_id} не найден",
        )

    update_data = payload.model_dump(exclude_unset=True)

    if "category_id" in update_data:
        category_id = update_data["category_id"]
        if category_id is not None and category_id not in categories:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Категория с id={category_id} не найдена",
            )
    if "location_id" in update_data:
        location_id = update_data["location_id"]
        if location_id is not None and location_id not in locations:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Местоположение с id={location_id} не найдено",
            )

    for field, value in update_data.items():
        setattr(post, field, value)

    posts[post_id] = post
    return PostInDB.model_validate(obj=post)


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: int) -> None:
    if post_id not in posts:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пост с id={post_id} не найден",
        )
    del posts[post_id]

