from app.behavior.animations import Animations



class BehaviorPlanner:


    def __init__(
        self,
        hardware
    ):

        self.hardware=hardware

        self.animations=Animations(
            hardware
        )



    def execute(
        self,
        state
    ):


        name = state.value



        if name=="idle":

            self.animations.idle()



        elif name=="engaged":

            self.animations.greeting()



        elif name=="waiting":

            self.animations.waiting()



        elif name=="attention_seeking":

            self.animations.seek_attention()