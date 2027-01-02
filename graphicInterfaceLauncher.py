"""
    open the graphic interface of senna: python graphicInterfaceLauncher.py
        - it shows the applications of the user (folder .senna/applications), their widgets, the mods and the settings
        - all the work is done by the class GraphicInterfaceApplication, a system opens it with GraphicInterface.enable(), a system opens it with GraphicInterface.enable()
"""

"""extra import"""
import sys

"""core imports"""
from classes.interfaces.graphicInterfaces.graphicInterfaceApplication import GraphicInterfaceApplication

if __name__ == "__main__":
    # python must not write files in the folder of a mod: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True
    # the folder is given by the GraphicInterface of a system, without it: .senna/home of the user
    sys.exit(GraphicInterfaceApplication.launch_home(*sys.argv[1:2]))
