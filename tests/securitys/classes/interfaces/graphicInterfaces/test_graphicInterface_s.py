"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.graphicInterface import *
from tests.commons.testHelpers.testInterfaces import *

class Test_graphicInterface_s(InterfacesTests, unittest.TestCase):
    """
        security testing class of the GraphicInterface

            heritage:
                InterfacesTests

            test list:
                a system can not give a bad value to the window
    """

    interfaceClass = GraphicInterface

    def test_security_bad_choices(self):
        interface = self.create_interface()
        interface.prepare_directory()
        choices = JsonFileTool.read_json_file(interface.get_data_path(INTERFACE_CHOICES_FILE_NAME))
        # only the choices of the window: never a page, a user or a token
        assert set(choices) == {"windowIsFullScreen", "taskBarSide", "taskBarAlignment", "lockDelay"}
