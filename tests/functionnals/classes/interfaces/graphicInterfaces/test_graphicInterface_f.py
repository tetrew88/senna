"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.interfaces.graphicInterfaces.graphicInterface import *
from tests.commons.testHelpers.testGraphics import *
from tests.commons.testHelpers.testInterfaces import *

class Test_graphicInterface_f(InterfacesTests, unittest.TestCase):
    """
        functional testing class of the GraphicInterface

            heritage:
                InterfacesTests

            test scenarios:
                the window of senna is really opened in memory, then closed
    """

    interfaceClass = GraphicInterface

    def test_functional_window_of_senna(self):
        # its own folder of the user: the real accounts are never read
        with mock.patch.dict(os.environ, {"HOME": self.directory, "USERPROFILE": self.directory}):
            interface = self.create_interface(interfaceLauncherPath="", interfaceBarSide="bottom")
            assert interface.enable() == True

        path = os.path.join(interface.interfaceDirectory, APPLICATION_DATA_FOLDER_NAME, APPLICATION_RUNNING_FILE_NAME)
        assert self.wait_for(lambda: ApplicationTool.read_process_record(interface.interfaceDirectory, APPLICATION_RUNNING_FILE_NAME) != {}, 30) == True, path
        time.sleep(1)
        assert (interface.interfaceState, interface.disable(20)) == ("open", True)
        assert self.get_events_names() == ["InterfaceOpened", "InterfaceClosed"]
