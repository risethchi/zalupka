from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional


@dataclass
class Category:
    id: int
    title: str
    description: str
    slug: str
    is_published: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Location:
    id: int
    name: str
    is_published: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Post:
    id: int
    title: str
    text: str
    pub_date: datetime
    author_login: str
    location_id: Optional[int]
    category_id: Optional[int]
    image: Optional[str] = None
    is_published: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Comment:
    id: int
    text: str
    post_id: int
    author_login: str
    created_at: datetime = field(default_factory=datetime.utcnow)


class PostManager:
    
    def __init__(self, posts: Dict[int, Post], categories: Dict[int, Category]):
        self._posts = posts
        self._categories = categories

    def all(self) -> List[Post]:
        return list(self._posts.values())

    def published(self) -> List[Post]:
    
        now = datetime.utcnow()
        result: List[Post] = []
        for post in self._posts.values():
            category = self._categories.get(post.category_id) if post.category_id else None
            if (
                post.is_published
                and post.pub_date <= now
                and (category is None or category.is_published)
            ):
                result.append(post)
        return result

    def get_related_objects(self, queryset: Optional[List[Post]] = None) -> List[Post]:
      
        if queryset is None:
            queryset = self.all()
        return queryset

