import cv2
import mediapipe as mp



class FaceDetector:


    def __init__(self):

        self.mesh = (
            mp.solutions.face_mesh
            .FaceMesh(

                max_num_faces=5,

                refine_landmarks=True,

                min_detection_confidence=0.5,

                min_tracking_confidence=0.5

            )
        )



    def detect(self, frame):

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        result = (
            self.mesh.process(rgb)
        )


        if not result.multi_face_landmarks:

            return []



        return result.multi_face_landmarks