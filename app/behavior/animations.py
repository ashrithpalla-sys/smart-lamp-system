import time



class Animations:


    def __init__(
        self,
        hardware
    ):

        self.hardware=hardware



    def idle(self):

        self.hardware.set_light(
            "dim"
        )



        self.hardware.move({

            "base":90,

            "neck":0,

            "head":0

        })



    def greeting(self):


        self.hardware.set_light(
            "warm"
        )


        self.hardware.move({

            "base":95,

            "neck":10,

            "head":-5

        })



    def waiting(self):


        self.hardware.set_light(
            "soft"
        )


        self.hardware.move({

            "neck":5

        })



    def seek_attention(self):


        self.hardware.set_light(
            "pulse"
        )


        self.hardware.move({

            "neck":20,

            "head":-10

        })


        time.sleep(0.5)


        self.hardware.move({

            "neck":0

        })