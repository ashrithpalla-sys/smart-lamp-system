from abc import ABC, abstractmethod



class HardwareInterface(ABC):


    @abstractmethod
    def move(
        self,
        joints
    ):
        pass



    @abstractmethod
    def set_light(
        self,
        state
    ):
        pass



    @abstractmethod
    def speak(
        self,
        text
    ):
        pass