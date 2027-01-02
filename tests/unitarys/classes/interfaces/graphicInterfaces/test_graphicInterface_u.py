"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.graphicInterface import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testInterfaces import *

class Test_graphicInterface_u(InterfacesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the GraphicInterface

            heritage:
                InterfacesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                commands
                first choices
                update and from_dict
    """

    coreClass = GraphicInterface

    def setUp(self):
        InterfacesTests.setUp(self)
        self.instance = GraphicInterface(interfaceDirectory=self.directory, interfaceIsFullScreen=True, interfaceBarSide="bottom", interfaceLockDelay=60, id=1, readOnly=False)

    def test_creation(self):
        interface = GraphicInterface()
        assert (interface.isConform, interface.interfaceName, interface.interfaceIsFullScreen, interface.interfaceBarSide, interface.interfaceLockDelay) == (True, "graphicInterface", False, "left", 300)
        assert isinstance(interface, Interface) == True
        assert "interfaceBarSide: bottom" in str(self.instance)
        self.instance._interfaceBarSide = "top"
        assert (str(self.instance), self.instance.to_dict()) == (NOT_CONFORM_TEXT, {})

    def test_attributes(self):
        for name, good, badValues in [("interfaceIsFullScreen", False, [1, "a"]), ("interfaceBarSide", "left", ["top", 1]), ("interfaceLockDelay", 0, [-1, True, 1.5, "1"])]:
            setattr(self.instance, name, good)
            assert getattr(self.instance, name) == good
            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    GraphicInterface(**{name: value})
        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.interfaceLockDelay = 1

    def test_commands(self):
        path = GraphicInterface.get_senna_launcher_path()
        assert os.path.isfile(path) == True
        # without launcher, it is the one of senna: there is no other spare one
        assert self.instance.get_interface_command() == self.instance.get_spare_command() == [ProcessTool.get_python_path(), path, self.directory]
        self.instance.interfaceLauncherPath = "mine.py"
        assert self.instance.get_interface_command()[1] == "mine.py"
        assert self.instance.get_spare_command()[1] == path
        assert self.instance.get_basic_directory() == os.path.join(os.path.expanduser("~"), ".senna", "home")

    def test_first_choices(self):
        assert self.instance.prepare_directory() == True
        assert JsonFileTool.read_json_file(self.instance.get_data_path(INTERFACE_CHOICES_FILE_NAME)) == {"windowIsFullScreen": True, "taskBarSide": "bottom", "taskBarAlignment": "start", "lockDelay": 60}

    def test_update(self):
        other = GraphicInterface(readOnly=False)
        for data in [{}, None, self.instance.to_dict() | {"interfaceBarSide": "top"}, self.instance.to_dict() | {"priority": 50}]:
            assert other.from_dict(data) == False
        assert other.from_dict(self.instance.to_dict()) == True
        assert other == self.instance
        assert other.update({"interfaceLockDelay": 5, "interfaceName": "b"}) == True
        assert (other.interfaceLockDelay, other.interfaceName, other.update({"unknown": 1})) == (5, "b", False)
