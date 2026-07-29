import serial
import json



class ArduinoDriver:


    def __init__(
        self,
        port,
        baudrate
    ):

        self.serial = serial.Serial(

            port,

            baudrate,

            timeout=1

        )



    def send(
        self,
        command
    ):


        payload=json.dumps(
            command
        )


        self.serial.write(

            payload.encode()

        )
    
from app.hardware.interface import HardwareInterface

class PhysicalLamp(
    HardwareInterface
):


    def __init__(
        self,
        arduino,
        leds,
        speaker
    ):

        self.arduino=arduino

        self.leds=leds

        self.speaker=speaker



    def move(
        self,
        joints
    ):

        self.arduino.send({

            "type":"motion",

            "joints":joints

        })



    def set_light(
        self,
        state
    ):

        self.leds.set(
            state
        )



    def speak(
        self,
        text
    ):

        self.speaker.speak(
            text
        )