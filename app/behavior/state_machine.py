from enum import Enum
import time



class LampState(Enum):

    IDLE = "idle"

    ENGAGED = "engaged"

    WAITING = "waiting"

    ATTENTION_SEEKING = (
        "attention_seeking"
    )



class BehaviorStateMachine:


    def __init__(self):

        self.state = LampState.IDLE

        self.state_changed = time.time()



    def transition(
        self,
        new_state
    ):

        if self.state != new_state:

            print(
                f"{self.state.value}"
                f" -> "
                f"{new_state.value}"
            )

            self.state=new_state

            self.state_changed=time.time()



    def update(
        self,
        world
    ):


        now=time.time()



        if not world.face_detected:

            self.transition(
                LampState.IDLE
            )

            return



        if world.eye_contact:


            self.transition(
                LampState.ENGAGED
            )

            return



        elapsed = (
            now -
            world.last_attention_time
        )


        if elapsed < 8:

            self.transition(
                LampState.WAITING
            )


        else:

            self.transition(
                LampState.ATTENTION_SEEKING
            )