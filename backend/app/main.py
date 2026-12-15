from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.ml.classifier import Classifier
from app.routers import accounts, auth, categories, emails, microsoft


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    classifier = Classifier()
    classifier.ensure_model_artifacts()
    app.state.classifier = classifier
    yield


app = FastAPI(title="ClasiMail", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api = APIRouter(prefix="/api/v1")


@api.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


api.include_router(auth.router)
api.include_router(microsoft.router)
api.include_router(accounts.router)
api.include_router(categories.router)
api.include_router(emails.router)
app.include_router(api)
