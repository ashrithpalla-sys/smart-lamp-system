import face_recognition



class IdentityRecognizer:


    def __init__(self):

        self.users={}



    def register(
        self,
        name,
        image
    ):


        encoding = (
            face_recognition
            .face_encodings(image)[0]
        )


        self.users[name]=encoding



    def identify(
        self,
        image
    ):


        encodings = (
            face_recognition
            .face_encodings(image)
        )


        if not encodings:

            return "unknown"



        current = encodings[0]



        for name, known in self.users.items():


            match = (
                face_recognition
                .compare_faces(

                    [known],

                    current

                )
            )


            if match[0]:

                return name



        return "unknown"