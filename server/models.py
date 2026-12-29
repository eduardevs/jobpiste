from datetime import date

from sqlmodel import Field, SQLModel


class ApplicationCreate(SQLModel):
    company: str
    position: str
    status: str = "applied"
    applied_on: date = Field(default_factory=date.today)


class Application(ApplicationCreate, table=True):
    id: int | None = Field(default=None, primary_key=True)
