from dataclasses import dataclass
from datetime import datetime



@dataclass
class ObjectMemory:


    id: int

    label: str

    confidence: float

    location: str

    first_seen: datetime

    last_seen: datetime

    times_seen: int



@dataclass
class UserMemory:


    name: str

    first_seen: datetime

    interactions: int