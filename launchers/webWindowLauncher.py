"""
    program which shows an application to one visitor, started by the class WebServer: python launchers/webWindowLauncher.py "folder of the application" "authorized checksum"
    (python launchers/webWindowLauncher.py "folder of the home page" home: it shows the home page of senna)
    (python launchers/webWindowLauncher.py "folder of the home page" interface "launcher of the interface": it shows the graphic interface of a system)
        - each visitor has its own program: if it crashes, the server and the other visitors continue
        - it speaks to the server by its input and its output: it does nothing if it is started by hand
        - all the work is done by the launch method of the class WebWindow
"""

"""extra import"""
import os
import sys

# python searches the core in the folder of senna, and not in the folder launchers
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

"""core imports"""
from globalValues import WEB_HOME_MARK
from globalValues import WEB_INTERFACE_MARK
from classes.applications.web.webWindow import WebWindow

if __name__ == "__main__":
    # python must not write files in the folder of the application: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True

    if len(sys.argv) == 4 and sys.argv[2] == WEB_INTERFACE_MARK and sys.stdin.isatty() == False:
        sys.exit(WebWindow.launch_interface(sys.argv[1], sys.argv[3]))
    elif len(sys.argv) == 3 and sys.stdin.isatty() == False:
        if sys.argv[2] == WEB_HOME_MARK:
            sys.exit(WebWindow.launch_home(sys.argv[1]))
        else:
            sys.exit(WebWindow.launch(sys.argv[1], sys.argv[2]))
    else:
        sys.exit("webWindowLauncher.py is started by senna: use webLauncher.py")
