from ultralytics import YOLO



class ObjectDetector:


    def __init__(
        self,
        model="yolo11n.pt"
    ):

        self.model = YOLO(
            model
        )



    def detect(
        self,
        frame
    ):


        results = self.model(

            frame,

            verbose=False

        )[0]


        objects=[]



        for box in results.boxes:


            objects.append({

                "label":
                results.names[
                    int(box.cls)
                ],


                "confidence":
                float(box.conf),


                "bbox":
                box.xyxy[0]
                .tolist()

            })


        return objects