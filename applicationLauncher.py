"""
    program which executes an application, started by senna: python applicationLauncher.py "folder of the application" "authorized checksum"
        - each application has its own program: if it crashes, senna continues
        - it is next to the folder globalValues: python finds then the classes of the core
        - all the work is done by the launch method of the class Application
"""

"""extra import"""
import sys

"""core imports"""
from classes.applications.application import Application

if __name__ == "__main__":
    # python must not write files in the folder of the application: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True

    if len(sys.argv) == 3:
        sys.exit(Application.launch(sys.argv[1], sys.argv[2]))
    else:
        sys.exit("applicationLauncher.py is started by senna: use the start method of the class Application")
