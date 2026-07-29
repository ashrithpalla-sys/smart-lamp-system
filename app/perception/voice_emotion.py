import numpy as np
import librosa



class VoiceEmotionDetector:


    def analyze(
        self,
        audio,
        sample_rate=16000
    ):


        energy = np.mean(
            np.abs(audio)
        )


        pitch = np.mean(

            librosa.yin(

                audio,

                fmin=50,

                fmax=400,

                sr=sample_rate

            )

        )


        if energy > 0.15 and pitch > 200:

            return "excited"



        if energy < 0.03:

            return "calm"



        return "neutral"