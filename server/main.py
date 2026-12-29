from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select

from database import create_tables, get_session
from models import Application, ApplicationCreate


@asynccontextmanager
async def lifespan(_: FastAPI):
    create_tables()
    yield


app = FastAPI(title="Job Search Tracker", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

SessionDep = Annotated[Session, Depends(get_session)]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/applications")
def list_applications(session: SessionDep) -> list[Application]:
    return list(session.exec(select(Application)).all())


@app.post("/applications", status_code=201)
def create_application(data: ApplicationCreate, session: SessionDep) -> Application:
    application = Application.model_validate(data)
    session.add(application)
    session.commit()
    session.refresh(application)
    return application
