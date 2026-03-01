from __future__ import annotations

from datetime import datetime
from typing import Dict

from models import Category, Comment, Location, Post, PostManager

categories: Dict[int, Category] = {}
locations: Dict[int, Location] = {}
posts: Dict[int, Post] = {}
comments: Dict[int, Comment] = {}

_category_id_seq = 0
_location_id_seq = 0
_post_id_seq = 0
_comment_id_seq = 0


def _next_id(seq_name: str) -> int:
    global _category_id_seq, _location_id_seq, _post_id_seq, _comment_id_seq

    if seq_name == "category":
        _category_id_seq += 1
        return _category_id_seq
    if seq_name == "location":
        _location_id_seq += 1
        return _location_id_seq
    if seq_name == "post":
        _post_id_seq += 1
        return _post_id_seq
    if seq_name == "comment":
        _comment_id_seq += 1
        return _comment_id_seq
    raise ValueError(f"Unknown sequence name: {seq_name}")


def get_next_category_id() -> int:
    return _next_id("category")


def get_next_location_id() -> int:
    return _next_id("location")


def get_next_post_id() -> int:
    return _next_id("post")


def get_next_comment_id() -> int:
    return _next_id("comment")

post_manager = PostManager(posts=posts, categories=categories)


def _seed_initial_data() -> None:
    if categories or locations or posts:
        
        return

    category_id = get_next_category_id()
    categories[category_id] = Category(
        id=category_id,
        title="Новости",
        description="Различные новости проекта",
        slug="news",
        is_published=True,
        created_at=datetime.utcnow(),
    )

    location_id = get_next_location_id()
    locations[location_id] = Location(
        id=location_id,
        name="Москва",
        is_published=True,
        created_at=datetime.utcnow(),
    )

    post_id = get_next_post_id()
    posts[post_id] = Post(
        id=post_id,
        title="Первый пост",
        text="Тестовый пост для проверки FastAPI.",
        pub_date=datetime.utcnow(),
        author_login="admin",
        location_id=location_id,
        category_id=category_id,
        image=None,
        is_published=True,
        created_at=datetime.utcnow(),
    )


_seed_initial_data()

