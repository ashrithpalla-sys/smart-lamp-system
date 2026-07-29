#include <Servo.h>

Servo base;
Servo shoulder;
Servo elbow;
Servo wrist;
Servo headPitch;
Servo headTilt;


void setup(){

  Serial.begin(115200);


  base.attach(3);

  shoulder.attach(5);

  elbow.attach(6);

  wrist.attach(9);

  headPitch.attach(10);

  headTilt.attach(11);

}



void loop(){


  if(Serial.available()){


    String command =
    Serial.readString();



    // JSON parsing would happen here

    // Example:
    // move joints based on received values


  }

}