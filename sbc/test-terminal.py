
import serial
import json
import time

PORT = '/dev/ttyUSB0'
BAUD = 9600

def main():
  ser = serial.Serial(PORT, BAUD, timeout=1)
  print(f"Listening on {PORT}")
  while(True):
    try:
      line = ser.readline().decode("utf-8").strip()
      if not line:
        continue
      data = json.loads(line)
      print(f"Altitude = {data['alt']} Meters, Pressure = {data['pres']} Pa")
    except json.JSONDecodeError:
      print(f"Bad Data: {line}")
    except KeyboardInterrupt:
      break
  ser.close()

if __name__ == "__main__":
  main() 
