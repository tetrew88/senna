"""
    program which shows an application to one visitor, started by the class WebServer: python webWindowLauncher.py "folder of the application" "authorized checksum"
    (python webWindowLauncher.py "folder of the home page" home: it shows the home page of senna)
        - each visitor has its own program: if it crashes, the server and the other visitors continue
        - it speaks to the server by its input and its output: it does nothing if it is started by hand
        - all the work is done by the launch method of the class WebWindow
"""

"""extra import"""
import sys

"""core imports"""
from globalValues import WEB_HOME_MARK
from classes.applications.web.webWindow import WebWindow

if __name__ == "__main__":
    # python must not write files in the folder of the application: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True

    if len(sys.argv) == 3 and sys.stdin.isatty() == False:
        if sys.argv[2] == WEB_HOME_MARK:
            sys.exit(WebWindow.launch_home(sys.argv[1]))
        else:
            sys.exit(WebWindow.launch(sys.argv[1], sys.argv[2]))
    else:
        sys.exit("webWindowLauncher.py is started by senna: use webLauncher.py")
