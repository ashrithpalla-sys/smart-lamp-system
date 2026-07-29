from dataclasses import dataclass, field
from typing import List
import time



@dataclass
class ObjectObservation:

    id: int

    label: str

    confidence: float

    bbox: list

    location: str

    timestamp: float



@dataclass
class WorldState:


    # Vision

    face_detected: bool = False

    eye_contact: bool = False


    # User

    current_user: str = "unknown"

    emotion: str = "neutral"

    speaking: bool = False



    # Interaction

    engaged: bool = False

    last_attention_time: float = field(
        default_factory=time.time
    )



    # Scene

    objects: List[ObjectObservation] = field(
        default_factory=list
    )



    # Conversation

    last_question: str = ""

    last_response: str = ""



world = WorldState()