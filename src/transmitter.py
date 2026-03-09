from cube_solver import Maneuver
from time import sleep
from src import solver
import serial

SerialPort = None

def setup():
    global SerialPort

    port = solver.Config['SerialPort']
    baud = solver.Config['BaudRate']
    SerialPort = serial.Serial(port=port, baudrate=baud)


def transmit(maneuver: Maneuver):
    print("Command:", str(maneuver))

    # TODO calc actual time
    sleep(1)
