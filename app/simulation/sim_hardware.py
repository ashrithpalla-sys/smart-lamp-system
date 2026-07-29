from app.hardware.interface import HardwareInterface



class SimulatedLamp(
    HardwareInterface
):


    def __init__(self):

        self.state="idle"

        self.light="off"



    def move(
        self,
        joints
    ):


        print(
            "Moving:",
            joints
        )



    def set_light(
        self,
        state
    ):


        self.light=state


        print(
            "Light:",
            state
        )



    def speak(
        self,
        text
    ):


        print(
            "Lamp says:",
            text
        )