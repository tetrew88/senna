"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.webInterfaces.webInterface import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testInterfaces import *

class Test_webInterface_u(InterfacesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the WebInterface

            heritage:
                InterfacesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                graphic interface
                url
                commands
                server choices
                update and from_dict
    """

    coreClass = WebInterface

    def setUp(self):
        InterfacesTests.setUp(self)
        self.instance = WebInterface(interfaceDirectory=self.directory, interfacePort=9000, interfaceIsOpenToTheHouse=True, interfaceGraphicDirectory="home", interfaceGraphicLauncherPath="mine.py", id=1, readOnly=False)

    def test_creation(self):
        interface = WebInterface()
        assert (interface.isConform, interface.interfaceName, interface.interfacePort, interface.interfaceIsOpenToTheHouse) == (True, WEB_INTERFACE_NAME, WEB_PORT, False)
        assert isinstance(interface, Interface) == True
        assert "interfacePort: 9000" in str(self.instance)
        self.instance._interfacePort = 0
        assert (str(self.instance), self.instance.to_dict()) == (NOT_CONFORM_TEXT, {})

    def test_attributes(self):
        for name, good, badValues in [("interfacePort", 8080, [0, 70000, True, "80"]), ("interfaceIsOpenToTheHouse", False, [1, "a"]), ("interfaceGraphicDirectory", "", [1, None]), ("interfaceGraphicLauncherPath", "", [1, None])]:
            setattr(self.instance, name, good)
            assert getattr(self.instance, name) == good
            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    WebInterface(**{name: value})
        self.instance.lock()
        for name, value in [("interfacePort", 1), ("interfaceIsOpenToTheHouse", True), ("interfaceGraphicDirectory", "a"), ("interfaceGraphicLauncherPath", "a")]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_graphic_interface(self):
        graphicInterface = GraphicInterface(interfaceDirectory="screen", interfaceLauncherPath="screen.py", readOnly=False)
        assert self.instance.set_graphic_interface(graphicInterface) == True
        assert (self.instance.get_graphic_directory(), self.instance.interfaceGraphicLauncherPath) == ("screen", "screen.py")
        # the one of senna, without folder
        assert self.instance.set_graphic_interface(GraphicInterface()) == True
        assert self.instance.get_graphic_directory() == GraphicInterface().get_basic_directory() == WebInterface().get_graphic_directory()
        assert (self.instance.set_graphic_interface(Interface()), WebInterface().set_graphic_interface(graphicInterface)) == (False, False)

    def test_url(self):
        assert self.instance.get_url() == f"https://{WebTool.get_house_address()}:9000"
        assert WebInterface().get_url() == f"http://{WEB_LOCAL_ADDRESS}:{WEB_PORT}"

    def test_commands(self):
        path = WebInterface.get_senna_launcher_path()
        assert os.path.isfile(path) == True
        assert self.instance.get_interface_command() == self.instance.get_spare_command() == [ProcessTool.get_python_path(), path, self.directory]
        self.instance.interfaceLauncherPath = "server.py"
        assert (self.instance.get_interface_command()[1], self.instance.get_spare_command()[1]) == ("server.py", path)
        assert self.instance.get_basic_directory() == os.path.join(os.path.expanduser("~"), ".senna", "web")

    def test_server_choices(self):
        assert self.instance.prepare_directory() == True
        assert JsonFileTool.read_json_file(self.instance.get_data_path(INTERFACE_CHOICES_FILE_NAME)) == {"port": 9000, "isOpenToTheHouse": True, "homeDirectory": "home", "launcherPath": "mine.py", "isSpared": True}

    def test_update(self):
        other = WebInterface(readOnly=False)
        for data in [{}, None, self.instance.to_dict() | {"interfacePort": 0}, self.instance.to_dict() | {"priority": 50}]:
            assert other.from_dict(data) == False
        assert other.from_dict(self.instance.to_dict()) == True
        assert other == self.instance
        assert other.update({"interfacePort": 5, "interfaceName": "b"}) == True
        assert (other.interfacePort, other.interfaceName, other.update({"unknown": 1})) == (5, "b", False)
