"""
    tools shared by the tests of the interfaces: real small programs take the place of the windows, in a temporary folder
"""

"""extra import"""
import os
import shutil
import tempfile
import time

"""core imports"""
from classes.interfaces.interface import *
from classes.tools.processTools.processTool import ProcessTool

# program which waits, closes itself when senna asks it, and writes the arguments that it received
WAITING_LAUNCHER = """
import os, sys, time
sys.path.insert(0, {root!r})
from classes.tools.applicationTools.applicationTool import ApplicationTool
ApplicationTool.write_running_file(sys.argv[1])
open(os.path.join(sys.argv[1], "opened"), "a").write(str(os.getpid()) + chr(10))
end = time.time() + 60
while time.time() < end and ApplicationTool.is_application_stop_asked(sys.argv[1]) == False:
    time.sleep(0.05)
"""
CRASHING_LAUNCHER = "raise SystemExit(3)"
STUBBORN_LAUNCHER = "import time; time.sleep(60)"
USER_CLOSING_LAUNCHER = "raise SystemExit(0)"

class InterfacesTests:
    """
        mother of the tests which open an interface: nothing is written in the folder of the user, and no window is opened
    """
    interfaceClass = Interface

    def setUp(self):
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory, ignore_errors=True)
        self.receivedEvents = []

    def create_launcher(self, code: str, name: str = "launcher"):
        """
            method used for write the program of an interface
        """
        path = os.path.join(self.directory, f"{name}.py")

        with open(path, "w", encoding="utf-8") as file:
            file.write(code.replace("{root!r}", repr(os.getcwd())))

        return path

    def create_interface(self, code: str = WAITING_LAUNCHER, **values):
        """
            method used for create an interface which keeps its events in receivedEvents, closed at the end of the test
        """
        values = {"interfaceName": "tests", "interfaceDirectory": os.path.join(self.directory, "data folder"), "interfaceLauncherPath": self.create_launcher(code), "readOnly": False} | values
        interface = self.interfaceClass(**values)
        interface.on_event = self.receivedEvents.append
        interface.get_interface_monitor().monitorInterval = 0.1
        self.addCleanup(interface.disable, 1)

        return interface

    def get_events_names(self):
        """
            method used for get the names of the classes of the received events
        """
        return [type(event).__name__ for event in self.receivedEvents]

    def wait_for(self, condition, timeout: float = 20):
        """
            method used for wait until a condition is true
        """
        endTime = time.monotonic() + timeout

        while condition() == False and time.monotonic() < endTime:
            time.sleep(0.02)

        return condition()

    def wait_opened(self, interface):
        """
            method used for wait until the program of the interface has started its work
        """
        path = os.path.join(interface.interfaceDirectory, "opened")
        assert self.wait_for(lambda: os.path.exists(path)) == True
