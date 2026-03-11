from cube_solver import Maneuver, Move
from time import sleep
from src import solver
from sys import stderr
import serial

SerialPort = None


MoveMap = {
    Move.U1: 'U',
    Move.U2: 'UU',
    Move.U3: 'u',

    Move.D1: 'D',
    Move.D2: 'DD',
    Move.D3: 'd',

    Move.F1: 'F',
    Move.F2: 'FF',
    Move.F3: "f",

    Move.B1: 'B',
    Move.B2: 'BB',
    Move.B3: 'b',

    Move.L1: 'L',
    Move.L2: 'LL',
    Move.L3: 'l',

    Move.R1: 'R',
    Move.R2: 'RR',
    Move.R3: 'r'
}


def setup():
    global SerialPort

    port = solver.Config['SerialPort']
    baud = solver.Config['BaudRate']

    try:
        SerialPort = serial.Serial(port=port, baudrate=baud)
    except Exception as e:
        print(f"Could not open serialport {port}@{baud}", file=stderr)
        print("Consider changing the port in config.json", file=stderr)
        print(e, file=stderr)
        exit(1)


def execute(maneuver: Maneuver):

    # translate cube-solver notation to serial format
    moves = [MoveMap[move] for move in maneuver.moves]
    moveStr = "".join(moves) + '!\n'
    print("Serial:", moveStr)

    SerialPort.write(moveStr.encode())

    # TODO calc actual time
    # sleep(1)
