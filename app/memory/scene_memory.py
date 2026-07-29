import time



class SceneMemoryManager:


    def __init__(
        self,
        database
    ):

        self.db=database

        self.pending={}



    def observe(
        self,
        objects
    ):


        for obj in objects:


            label=obj["label"]



            if label not in self.pending:

                self.pending[label]=0



            self.pending[label]+=1



            # seen for ~1 second

            if self.pending[label] >= 30:


                self.remember(obj)


                self.pending[label]=0



    def remember(
        self,
        obj
    ):


        location = (
            self.estimate_location(
                obj["bbox"]
            )
        )


        self.db.add_object(

            obj["label"],

            obj["confidence"],

            location

        )



    def estimate_location(
        self,
        bbox
    ):


        x1,y1,x2,y2=bbox


        center=(x1+x2)/2



        if center < 400:

            return "left side"



        elif center < 850:

            return "center"



        return "right side"