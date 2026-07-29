from app.simulation.world import SimulationWorld



def test_object_memory():


    world = SimulationWorld()


    world.place_object(

        "cup",

        "table"

    )


    assert (

        world.objects[0]["label"]

        ==
        
        "cup"

    )