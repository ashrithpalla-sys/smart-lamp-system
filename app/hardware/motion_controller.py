from app.hardware.servo import Servo



class MotionController:


    def __init__(self):


        self.joints={

            "base":
            Servo("base"),


            "shoulder":
            Servo("shoulder"),


            "elbow":
            Servo("elbow"),


            "wrist":
            Servo("wrist"),


            "head_pitch":
            Servo("head_pitch"),


            "head_tilt":
            Servo("head_tilt")

        }



    def move(
        self,
        positions
    ):


        for joint,angle in positions.items():


            if joint in self.joints:

                self.joints[joint].move(
                    angle
                )