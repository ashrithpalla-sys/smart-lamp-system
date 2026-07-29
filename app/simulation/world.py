import time



class SimulationWorld:


    def __init__(self):


        self.user_present=False

        self.eye_contact=False

        self.objects=[]

        self.user_name="unknown"



    def enter_room(
        self,
        name="User"
    ):


        self.user_present=True

        self.user_name=name


        print(
            f"{name} entered"
        )



    def look_at_lamp(self):

        self.eye_contact=True


        print(
            "User looking at lamp"
        )



    def look_away(self):

        self.eye_contact=False


        print(
            "User looking away"
        )



    def place_object(
        self,
        name,
        location
    ):


        self.objects.append({

            "label":name,

            "location":location,

            "time":time.time()

        })


        print(

            f"Placed {name} at {location}"

        )



    def leave_room(self):

        self.user_present=False

        self.eye_contact=False