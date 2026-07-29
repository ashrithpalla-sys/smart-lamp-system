from app.behavior.state_machine import (
    BehaviorStateMachine,
    LampState
)



def test_initial_state():

    fsm=BehaviorStateMachine()


    assert (

        fsm.state

        ==

        LampState.IDLE

    )