from app.hardware.interface import HardwareInterface



class LampSimulator(
    HardwareInterface
):


    def move(
        self,
        joints
    ):

        print(
            "\n[MOTION]"
        )

        for joint,value in joints.items():

            print(
                joint,
                "=",
                value
            )



    def set_light(
        self,
        state
    ):

        print(
            "[LIGHT]",
            state
        )



    def speak(
        self,
        text
    ):

        print(
            "[VOICE]",
            text
        )