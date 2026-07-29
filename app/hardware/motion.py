from dataclasses import dataclass



@dataclass
class JointPosition:


    base:int = 90

    shoulder:int = 90

    elbow:int = 90

    wrist:int = 90

    head_pitch:int = 90

    head_tilt:int = 90