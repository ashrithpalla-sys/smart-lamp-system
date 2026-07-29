class GazeEstimator:


    def looking_at_camera(
        self,
        landmarks
    ):


        nose = landmarks.landmark[1]


        left_eye = (
            landmarks.landmark[33]
        )

        right_eye = (
            landmarks.landmark[263]
        )


        eye_center = (
            left_eye.x +
            right_eye.x
        ) / 2



        deviation = abs(
            nose.x-eye_center
        )


        return deviation < 0.04