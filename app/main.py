import asyncio


from app.config import config

from app.core.scheduler import Scheduler

from app.core.pipeline import LampPipeline


from app.perception.camera import Camera
from app.perception.face import FaceDetector
from app.perception.gaze import GazeEstimator
from app.perception.objects import ObjectDetector


from app.behavior.state_machine import (
    BehaviorStateMachine
)



async def main():


    camera = Camera(
        config["camera"]["index"]
    )


    camera.start()



    pipeline = LampPipeline(

        camera,

        FaceDetector(),

        GazeEstimator(),

        ObjectDetector(),

        BehaviorStateMachine()

    )



    scheduler = Scheduler()



    scheduler.add(
        pipeline.vision_loop()
    )


    scheduler.add(
        pipeline.behavior_loop()
    )


    await scheduler.start()



if __name__=="__main__":

    asyncio.run(
        main()
    )