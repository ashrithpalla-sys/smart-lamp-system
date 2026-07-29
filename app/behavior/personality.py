class Personality:


    def __init__(self):

        self.traits={

            "curiosity":0.7,

            "energy":0.5,

            "playfulness":0.6

        }



    def intensity(self):

        return (
            self.traits["energy"]
        )
    
    async def behavior_loop(self):

        while True:


            self.fsm.update(
                world
            )


            self.planner.execute(
                self.fsm.state
            )


            await asyncio.sleep(
                0.1
            )