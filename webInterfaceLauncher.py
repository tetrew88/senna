"""
    show the graphic interface of senna in the browsers: python webInterfaceLauncher.py
        - the visitors use their accounts, and see the same interface as on the screen
        - all the work is done by the class WebApplication, a system opens it with WebInterface.enable()
        - for choose the port or the house by hand, see webLauncher.py
"""

"""extra import"""
import sys

"""core imports"""
from classes.applications.webApplication import WebApplication

if __name__ == "__main__":
    # python must not write files in the folder of an application: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True
    # the folder is given by the WebInterface of a system, without it: .senna/web of the user
    sys.exit(WebApplication.launch_interface(*sys.argv[1:2]))
