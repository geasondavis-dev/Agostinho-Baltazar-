from pyfirmata import Arduino
import time

board = Arduino('COM4')

led = board.get_pin('d:8:o')

led.write(1)
time.sleep(3)
led.write(0)