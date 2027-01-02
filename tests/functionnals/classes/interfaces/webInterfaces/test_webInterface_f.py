"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.webInterfaces.webInterface import *
from tests.commons.testHelpers.testInterfaces import *
from tests.commons.testHelpers.testWebs import *

# interface of a system: its own window, with a text that senna does not have
SYSTEM_LAUNCHER = """
import sys
sys.path.insert(0, {root!r})
from classes.interfaces.graphicInterfaces.graphicInterfaceApplication import GraphicInterfaceApplication

class SystemInterface(GraphicInterfaceApplication):
    def create_content(self, window):
        GraphicInterfaceApplication.create_content(self, window)
        self.write_log("interface of the system")

if __name__ == "__main__":
    sys.exit(SystemInterface(applicationDirectory=sys.argv[1], applicationName="system", readOnly=False).run())
"""

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webInterface_f(InterfacesTests, unittest.TestCase):
    """
        functional testing class of the WebInterface: real server, real programs of the visitors, the browser is replaced by a Visitor

            heritage:
                InterfacesTests

            test scenarios:
                a visitor logs in and sees the interface of the system, then the system closes it
                the interface of the system can not be opened: the one of senna takes its place, or nothing if the system does not want it
    """

    interfaceClass = WebInterface

    def open_interface(self, code: str, **values):
        """
            method used for open the web interface of a system, its folder of the user is the temporary folder: the real accounts are never read
        """
        patch = mock.patch.dict(os.environ, {"HOME": self.directory, "USERPROFILE": self.directory})
        patch.start()
        self.addCleanup(patch.stop)
        manager = UserManager.create_computer_manager(os.path.join(self.directory, ".senna", "users"))
        assert manager.create_first_administrator("tetrew", TESTED_PASSWORD) == True
        graphicInterface = GraphicInterface(interfaceDirectory=os.path.join(self.directory, "home"), interfaceLauncherPath=self.create_launcher(code, "graphicLauncher"), readOnly=False)
        assert graphicInterface.prepare_directory() == True
        interface = self.create_interface(interfaceLauncherPath="", interfacePort=get_free_port(), **values)
        assert interface.set_graphic_interface(graphicInterface) == True
        assert interface.enable() == True

        return interface

    def enter(self, interface, **values):
        """
            method used for log in as a browser, when the server is ready

                return:
                    tuple (the Visitor, its first picture)
        """
        visitors = []

        def connect_visitor():
            try:
                visitors.append(Visitor(interface.interfacePort))
            except OSError:
                time.sleep(0.1)

            return visitors != []

        assert self.wait_for(connect_visitor, 30) == True
        self.addCleanup(visitors[0].close)

        return visitors[0], visitors[0].enter_home(userName="tetrew", **values)

    def read_home_log(self):
        """
            method used for read the log of the interface of the system
        """
        return FileTool.read_file(os.path.join(self.directory, "home", APPLICATION_DATA_FOLDER_NAME, APPLICATION_LOG_FILE_NAME)) or ""

    def test_functional_interface_of_the_system(self):
        interface = self.open_interface(SYSTEM_LAUNCHER)
        visitor, picture = self.enter(interface, width=900, height=500)
        # the window has the size of the browser, as on a screen
        assert struct.unpack("<HH", picture[:4]) == (900, 500)
        assert "interface of the system" in self.read_home_log()
        visitor.send(kind="arrow", arrow="right")
        visitor.send(kind="size", width=500, height=400, pixelRatio=1)
        assert struct.unpack("<HH", visitor.receive("picture")[:4]) == (500, 400)
        assert interface.disable(20) == True
        assert self.get_events_names() == ["InterfaceOpened", "InterfaceClosed"]

    def test_functional_spare_interface(self):
        interface = self.open_interface("raise RuntimeError('broken')")
        visitor, picture = self.enter(interface, width=900, height=500)
        assert struct.unpack("<HH", picture[:4]) == (900, 500)
        assert "can not be shown in the browser" in self.read_home_log()

    def test_functional_without_spare_interface(self):
        interface = self.open_interface("raise RuntimeError('broken')", interfaceIsSpared=False)
        assert self.enter(interface)[1] is None
