from app.state import world



class VirtualSensors:


    def __init__(
        self,
        simulation
    ):

        self.sim=simulation



    def update(self):


        world.face_detected = (
            self.sim.user_present
        )


        world.eye_contact = (
            self.sim.eye_contact
        )


        world.current_user = (
            self.sim.user_name
        )


        world.objects = (
            self.sim.objects
        )