# Two-Button Laptop Video Remote

## Project Overview

A beginner electronics and programming project designed to create a physical two-button remote for controlling video playback on a laptop.

The device uses an Arduino Uno R3 and two pushbuttons to control rewinding and skipping forward through videos.

## Project Objectives

- Build a physical two-button controller.
- Use Arduino to detect button presses.
- Connect the Arduino to a laptop through USB.
- Use Python to translate button presses into keyboard commands.
- Create a compact, comfortable handheld device.

## Hardware

- Arduino Uno R3
- Two tactile pushbuttons
- Breadboard
- Jumper wires
- USB cable

## Software and Technologies

- Arduino IDE
- Python 3.12
- PySerial
- PyAutoGUI

## How It Works

1. The user presses one of the physical buttons.
2. The Arduino detects the button press.
3. The Arduino sends a message to the laptop over serial communication.
4. Python receives the message.
5. Python sends the corresponding keyboard shortcut.

| Button | Function |

| Rewind | Go back 10 seconds |
| Forward | Skip forward 10 seconds |

## Project Evidence

- `arduino/` – Arduino source code
- `python/` – Python source code
- `documentation/` – Project report
- `evidence/videos/` – Demonstration videos

## Skills Developed

- Python programming
- Arduino programming
- Electronics and breadboard construction
- Serial communication
- Hardware troubleshooting
- Testing and debugging

## Future Improvements

- Develop a compact handheld enclosure.
- Improve the physical layout of the buttons.
- Refine the circuit and user experience.
