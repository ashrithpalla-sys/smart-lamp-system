import time



class InterruptionManager:


    def __init__(self):

        self.last_action=0

        self.cooldown=10



    def can_interrupt(
        self,
        world
    ):


        if world.speaking:

            return False



        if (
            time.time()
            -
            self.last_action
            <
            self.cooldown
        ):

            return False



        return True



    def record_interrupt(self):

        self.last_action=time.time()