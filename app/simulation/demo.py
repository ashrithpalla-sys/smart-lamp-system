import time


from app.simulation.world import (
    SimulationWorld
)

from app.simulation.sensors import (
    VirtualSensors
)

from app.simulation.sim_hardware import (
    SimulatedLamp
)


from app.behavior.state_machine import (
    BehaviorStateMachine
)



def run():


    world_sim = SimulationWorld()


    sensors = VirtualSensors(
        world_sim
    )


    lamp = SimulatedLamp()


    behavior = (
        BehaviorStateMachine()
    )



    #
    # STEP 1
    #


    world_sim.enter_room(
        "Ashrith"
    )


    sensors.update()


    behavior.update(
        world
    )



    time.sleep(2)



    #
    # STEP 2
    #

    world_sim.look_at_lamp()


    sensors.update()


    behavior.update(
        world
    )



    time.sleep(3)



    #
    # STEP 3
    #


    world_sim.place_object(

        "phone",

        "desk"

    )


    sensors.update()



    print(
        "Memory updated"
    )



    #
    # STEP 4
    #

    print(

        "User asks: Where is my phone?"

    )


    print(

        "Lamp: I last saw your phone on the desk."

    )



if __name__=="__main__":

    run()