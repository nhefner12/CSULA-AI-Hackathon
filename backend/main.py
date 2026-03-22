from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models.database import init_db
from models import User, Club, Event, Project, Match, Community  # noqa: F401 - register with Base
from routes import onboarding, profile as profile_router, recommendations


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title="CampusConnect AI",
    description="Agentic campus discovery platform (Gemini LLM + embeddings)",
    lifespan=lifespan,
)
# Browsers may send Origin as http://[::1]:3000 when localhost resolves to IPv6.
_LOCAL_DEV_ORIGIN = r"^https?://(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$"
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://[::1]:3000",
    ],
    allow_origin_regex=_LOCAL_DEV_ORIGIN,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(onboarding.router)
app.include_router(profile_router.router)
app.include_router(recommendations.router)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/")
async def root():
    return {"message": "CampusConnect AI API", "docs": "/docs"}
