#include <Wire.h>
#include <Adafruit_BMP085.h>

Adafruit_BMP085 bmp;

void setup() {
  Serial.begin(9600);
  if (!bmp.begin()) {
    Serial.println("Couldn't find a valid BMP085/BMP180 Sensor, check wiring!");
    while (1) {}
  }
}

void loop() {
  Serial.print("Altitude = ");
  Serial.print(bmp.readAltitude());
  Serial.println(" Meters");

  Serial.print("Pressure = ");
  Serial.print(bmp.readSealevelPressure());
  Serial.println(" Pa");

  Serial.println();
  delay(5000);
}