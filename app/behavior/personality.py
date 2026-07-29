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