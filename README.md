# Facial Recognition Technology for Residential Security

**Academic Technology Project | Computer Vision | Python | Embedded Systems**

## 1. Project Overview

The Facial Recognition Technology for Residential Security is an academic technology project developed to explore the application of facial recognition and electronic automation in residential access control.

The system captures facial images through a webcam, analyzes facial characteristics and compares them with previously registered individuals. Based on the recognition result, it determines whether access should be authorized or denied.

For authorized individuals, an Arduino-controlled servo motor simulates the opening of an access door. LEDs provide visual feedback about the system's operating status.

## 2. Project Background

This project was developed and presented by Agostinho Baltazar as part of his final secondary school project (Professional Aptitude Project – PAP), demonstrating practical knowledge of programming, computer vision, facial recognition and embedded systems.

## 3. Main Objectives

- Explore facial recognition technology for residential security.
- Develop an automated access control prototype.
- Identify registered and unregistered individuals.
- Integrate computer vision with electronic hardware.
- Apply programming concepts to a practical technological challenge.

## 4. Main Features

- Facial detection and recognition.
- Identification of registered individuals.
- Authorized and unauthorized access decisions.
- Servo motor control through Arduino.
- LED-based visual status indicators.
- Communication between Python and Arduino.

## 5. Technologies and Tools

| Technology | Application |
|---|---|
| Python | Main programming language |
| C++ | Arduino programming |
| OpenCV | Image processing and computer vision |
| Dlib | Facial analysis |
| Face Recognition | Facial recognition |
| NumPy | Numerical operations |
| CVZone | Computer vision utilities |
| PyFirmata | Python-Arduino communication |
| CMake | Build configuration |
| PyCharm | Development environment |

## 6. Hardware Components

- Logitech C720 Webcam
- Arduino Uno R3
- Micro Servo 99
- Computer
- LEDs

## 7. System Operation

1. The webcam captures an individual's face.
2. The software detects and analyzes the face.
3. Facial information is compared with registered individuals.
4. The system determines whether access is authorized or denied.
5. The Arduino controls the servo motor and LEDs according to the result.

## 8. Testing and Results

The prototype was tested using images of registered and unregistered individuals.

The tests demonstrated the system's ability to analyze facial images, recognize registered individuals and identify images that were not associated with registered users.

Screenshots documenting the recognition process and access decisions are available in the [`screenshots`](screenshots/) folder.

## 9. Project Structure

- `main.py` – Main project program.
- `Project02.py` – Facial recognition implementation.
- `Servo.py` – Servo motor control.
- `Teste.py` – Testing program.
- `requirements.txt` – Python dependencies.
- `hardware/` – Electronic wiring documentation.
- `screenshots/` – Project testing screenshots.

## 10. Learning Outcomes

This project provided practical experience in:

- Python programming.
- Computer vision and image processing.
- Facial recognition technologies.
- Microcontroller programming.
- Software and hardware integration.
- Development and testing of technological prototypes.

## 11. Project Status

Academic prototype developed and presented as part of secondary technical education. Source code and available technical documentation are included in this repository.

## Author

**Agostinho De Sousa Baltazar**
