import asyncio

from app.state import world

from app.utils.logger import logger



class LampPipeline:


    def __init__(
        self,
        camera,
        face,
        gaze,
        objects,
        behavior
    ):

        self.camera=camera

        self.face=face

        self.gaze=gaze

        self.objects=objects

        self.behavior=behavior



    async def vision_loop(self):


        while True:


            frame = (
                self.camera
                .get_frame()
            )


            if frame is None:

                await asyncio.sleep(
                    0.01
                )

                continue



            landmarks = (
                self.face
                .detect(frame)
            )


            if landmarks:


                world.face_detected=True


                world.eye_contact = (
                    self.gaze
                    .looking_at_camera(
                        landmarks
                    )
                )


            else:

                world.face_detected=False

                world.eye_contact=False



            detections = (
                self.objects
                .detect(frame)
            )


            world.objects = detections



            await asyncio.sleep(
                0.03
            )



    async def behavior_loop(self):


        while True:


            self.behavior.update(
                world
            )


            await asyncio.sleep(
                0.1
            )