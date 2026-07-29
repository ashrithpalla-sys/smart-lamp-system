import cv2
import threading


class Camera:


    def __init__(
        self,
        index=0,
        width=1280,
        height=720
    ):

        self.cap = cv2.VideoCapture(index)

        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            width
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            height
        )


        self.frame = None

        self.running = False



    def start(self):

        self.running = True

        thread = threading.Thread(
            target=self.update,
            daemon=True
        )

        thread.start()



    def update(self):

        while self.running:

            success, frame = (
                self.cap.read()
            )


            if success:

                self.frame = frame



    def get_frame(self):

        return self.frame



    def stop(self):

        self.running=False

        self.cap.release()