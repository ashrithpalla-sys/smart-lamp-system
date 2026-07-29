class Servo:


    def __init__(
        self,
        name,
        minimum=0,
        maximum=180
    ):

        self.name=name

        self.minimum=minimum

        self.maximum=maximum

        self.position=90



    def move(
        self,
        angle
    ):


        angle=max(

            self.minimum,

            min(
                angle,
                self.maximum
            )

        )


        self.position=angle


        print(
            f"{self.name}: {angle}"
        )