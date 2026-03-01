from __future__ import annotations

from typing import List

from fastapi import APIRouter, HTTPException, status

from models import Category
from schemas.categories import CategoryCreate, CategoryInDB, CategoryUpdate
from storage import categories, get_next_category_id


router = APIRouter()


@router.get("/", response_model=List[CategoryInDB], status_code=status.HTTP_200_OK)
async def list_categories() -> list[CategoryInDB]:
    return [CategoryInDB.model_validate(obj=cat) for cat in categories.values()]


@router.get(
    "/{category_id}",
    response_model=CategoryInDB,
    status_code=status.HTTP_200_OK,
)
async def get_category(category_id: int) -> CategoryInDB:
    category = categories.get(category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Категория с id={category_id} не найдена",
        )
    return CategoryInDB.model_validate(obj=category)


@router.post(
    "/",
    response_model=CategoryInDB,
    status_code=status.HTTP_201_CREATED,
)
async def create_category(payload: CategoryCreate) -> CategoryInDB:
    category_id = get_next_category_id()
    category = Category(
        id=category_id,
        title=payload.title,
        description=payload.description,
        slug=payload.slug,
        is_published=payload.is_published,
    )
    categories[category_id] = category
    return CategoryInDB.model_validate(obj=category)


@router.put(
    "/{category_id}",
    response_model=CategoryInDB,
    status_code=status.HTTP_200_OK,
)
async def update_category(
    category_id: int,
    payload: CategoryUpdate,
) -> CategoryInDB:
    category = categories.get(category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Категория с id={category_id} не найдена",
        )

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(category, field, value)

    categories[category_id] = category
    return CategoryInDB.model_validate(obj=category)


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_category(category_id: int) -> None:
    if category_id not in categories:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Категория с id={category_id} не найдена",
        )
    del categories[category_id]

