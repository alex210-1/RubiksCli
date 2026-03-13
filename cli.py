#!/usr/bin/python3

from src import solver, transmitter
import signal

def main():
    solver.setup()
    transmitter.setup()
    
    signal.signal(signal.SIGINT, sigint_handler)

    print_help()
    solver.display()

    command_loop()


def command_loop():
    while(True):
        try:
            line = input(">>> ")

            parts = line.split(" ", maxsplit=1)
            cmd = parts[0]
            args = parts[1] if len(parts) > 1 else None

            match cmd.lower():
                case "help":
                    print_help()
                case "load":
                    solver.load_string(args)
                case "scramble":
                    solver.scramble(args)
                case "solve":
                    solver.solve()
                case "display":
                    solver.display()
                case "idle":
                    solver.idle()
                case "exit":
                    solver.save_file()
                    exit(0)
                case _:
                    print("Invalid command")

        except Exception as e:
            print(e)


def print_help():
    print("""
    Rubiks CLI by 0xC01DC0FFEE
        
    Available Commands:
          
    ➤ help
        Displays this message
    
    ➤ load <cube state string>
        Loads a the cube configuration from a string. 
        Use this for initial setup or after a failure.
        Use the Java-Gui to enter the cube state and generate this string.
    
    ➤ scramble [N]
        Applies a series of [N] random moves.
    
    ➤ solve
        Solves the cube. 

    ➤ idle [interval seconds]
        Activates idle mode. Slowly performs random moves.
    
    ➤ display
        Print the current cube state.
    
    ➤ exit
        Save cube config to disk and shut down.
        You can also just use Ctrl+C.
    """)


def sigint_handler(signum, frame):
    print("\nSIGINT received. Saving cube state...")
    solver.save_file()
    print("Done. Shutting down")
    exit(0)

if __name__ == "__main__":
    main()
