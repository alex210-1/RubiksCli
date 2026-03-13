import json
import threading
from src import transmitter
from cube_solver import Cube, Kociemba, Maneuver
from colors import color

solver = Kociemba()

Config = None
CubeState: Cube = None

def setup():
    global Config, CubeState

    with open('config.json') as f:
        Config = json.load(f)
    
    try:
        with open('cube.state') as f:
            repr = f.read()
            CubeState = Cube(repr=repr)
            print("Cube state restored from file")
    except:
        CubeState = Cube()
        print("Couldn't restore previous cube state. Using solved cube.")
    

def load_string(repr: str):
    global CubeState
    try:
        CubeState = Cube(repr=repr)
    except:
        print("Could not load cube state")

    display()


def save_file():
    with open('cube.state', 'w') as f:
        f.write(CubeState.__repr__())


def scramble(args: str | None):
    print("Scrambling...")
    N = Config['ScrambleMoves'] if args is None else int(args)
        
    moves = Maneuver.random(N)
    CubeState.apply_maneuver(moves)
    transmitter.execute(moves)


def solve():
    print("Calculating Solution...")
    solution = solver.solve(CubeState)

    print("Solution found:", str(solution))
    print("Executing...")

    CubeState.apply_maneuver(solution)
    transmitter.execute(solution)


def idle(args: str | None):
    interval = Config["IdleInterval"] if args is None else float(args)

    stop_event = threading.Event()
    waiter = threading.Thread(target=_idle_worker, daemon=True, args=(stop_event,))
    waiter.start()

    while not stop_event.is_set():
        move = Maneuver.random(length=1)
        CubeState.apply_maneuver(move)
        transmitter.execute(move)

        if stop_event.wait(timeout=interval):
            break

    waiter.join()


def _idle_worker(stop_event: threading.Event):
    input("Idling... Press Enter to stop\n")
    stop_event.set()


def display():
    state = str(CubeState)

    if Config["DisplayColor"]:
        state = state.replace("R ", color("██", fg='red'))
        state = state.replace("G ", color("██", fg='green'))
        state = state.replace("B ", color("██", fg='blue'))
        state = state.replace("Y ", color("██", fg='yellow'))
        state = state.replace("O ", color("██", fg='orange'))
        state = state.replace("W ", color("██", fg='white'))
        state = state.replace("|", " ")
        state = state.replace("-", "")

    print(state)
