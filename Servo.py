from pyfirmata import Arduino,SERVO
import time

board = Arduino('COM4')

board.digital[8].mode = SERVO

def rotateServo(angle):
    board.digital[8].write(angle)
    time.sleep(0.015)

while True:
    x = input('digite o ângulo')
    rotateServo(x)