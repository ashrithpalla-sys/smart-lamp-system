from dataclasses import dataclass
from typing import Any
import time



@dataclass
class Message:


    event: str

    payload: Any

    timestamp: float = time.time()