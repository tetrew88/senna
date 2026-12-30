"""
    program which executes an application, started by senna: python launchers/applicationLauncher.py "folder of the application" "authorized checksum"
        - each application has its own program: if it crashes, senna continues
        - it is in the folder launchers: it gives the folder of senna to python, which finds then the classes of the core
        - all the work is done by the launch method of the class Application
"""

"""extra import"""
import os
import sys

# python searches the core in the folder of senna, and not in the folder launchers
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

"""core imports"""
from classes.applications.application import Application

if __name__ == "__main__":
    # python must not write files in the folder of the application: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True

    if len(sys.argv) == 3:
        sys.exit(Application.launch(sys.argv[1], sys.argv[2]))
    else:
        sys.exit("applicationLauncher.py is started by senna: use the start method of the class Application")
