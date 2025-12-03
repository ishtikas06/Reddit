from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.utils.seed import seed_roles, seed_admin

from src.api.community import router as community_router
from src.api.user import router as user_router
from src.api.auth import router as auth_router
from src.api.community_user import router as community_user_router
from src.api.posts import router as post_router

if __name__ == "main":

    # @asynccontextmanager
    # async def lifespan1(app: FastAPI):
    #     seed_roles()
    #     yield

    @asynccontextmanager
    async def lifespan2(app: FastAPI):
        seed_admin()
        yield

    app = FastAPI(title="Reddit-like discussion platform", lifespan=lifespan2)

    app.include_router(user_router)
    app.include_router(auth_router)
    app.include_router(community_router)
    app.include_router(community_user_router)
    app.include_router(post_router)

    @app.get("/", response_model=dict)
    def root():
        return {"message": "Reddit-like discussion platform"}