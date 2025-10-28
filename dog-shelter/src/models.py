from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4


class Sex(str, Enum):
    Male = "Male"
    Female = "Female"


class Weight(BaseModel):
    mass_kg: float = Field(..., gt=0, description="mass_kg must be greater than 0")
    last_measured: datetime


class Feeding(BaseModel):
    amount_kg: float = Field(..., gt=0, description="amount_kg must be greater than 0")
    cron_schedule: str
    last_measured: datetime


class Activity(BaseModel):
    last_walk: datetime
    cron_schedule: str
    duration_min: int = Field(..., gt=0, description="duration_min must be greater than 0")


class Dog(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    sex: Sex
    birthdate: datetime
    condition: str
    breed: str
    color:str
    weight: Weight
    feeding: Feeding
    activity: Activity
    is_vaccinated: bool