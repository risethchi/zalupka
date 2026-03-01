from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from api.base import router as base_router
from api.categories import router as categories_router
from api.comments import router as comments_router
from api.posts import router as posts_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="FastAPI Blog Example",
        description=(
            "Задание 1: Необходимо создать пустое приложение на FastApi, перенести туда все модели из Django приложения (до 8 спринта включительно) и создать несколько тестовых Api на основе GET, POST, PUT, DELETE методов REST."
        ),
        version="1.0.0",
        root_path="/api/v1",
    )
    app.add_middleware(
        CORSMiddleware,  # type: ignore
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(base_router, prefix="/base", tags=["Base APIs"])
    app.include_router(categories_router, prefix="/categories", tags=["Categories"])
    app.include_router(posts_router, prefix="/posts", tags=["Posts"])
    app.include_router(comments_router, prefix="/comments", tags=["Comments"])

    return app
