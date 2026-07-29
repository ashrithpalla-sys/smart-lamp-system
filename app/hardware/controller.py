class LampController:


    def __init__(
        self,
        hardware
    ):

        self.hardware=hardware



    def greet(self):

        self.hardware.set_light(
            "warm"
        )


        self.hardware.move({

            "base":90,

            "head_pitch":70,

            "head_tilt":110

        })


        self.hardware.speak(
            "Hello, nice to see you"
        )



    def curious(self):

        self.hardware.move({

            "head_tilt":130

        })



    def idle(self):

        self.hardware.set_light(
            "idle"
        )