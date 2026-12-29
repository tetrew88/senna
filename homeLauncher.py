"""
    open the home page of senna: python homeLauncher.py
        - it shows the applications of the user (folder .senna/applications), their widgets, the mods and the settings
        - all the work is done by the class HomeApplication
"""

"""extra import"""
import sys

"""core imports"""
from classes.applications.homeApplication import HomeApplication

if __name__ == "__main__":
    # python must not write files in the folder of a mod: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True
    sys.exit(HomeApplication.launch_home())
