# Importing the necessary libraries
import serial
import time
import pyautogui

#here we will connect to the arduino
arduino = serial.Serial("COM7", 9600, timeout=1)

#for this part allows for the arduino to restart
time.sleep(2)

print("Video remote is ready!")
print("press Ctrl+C to stop.")

try:
    while True:
        message = arduino.readline().decode("utf-8").strip()

        if message == "REWIND":
            pyautogui.press("j")
            print("Rewind 10 seconds")

        elif message == "FORWARD":
            pyautogui.press("l")
            print("Forward 10 seconds")
            
except KeyboardInterrupt:
    print("Remote stopped.")

finally:
    arduino.close()
