"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.webInterfaces.webInterface import *
from tests.commons.testHelpers.testInterfaces import *
from tests.commons.testHelpers.testWebs import *

class Test_webInterface_s(InterfacesTests, unittest.TestCase):
    """
        security testing class of the WebInterface

            heritage:
                InterfacesTests

            test list:
                closed by default
                no secret in the parameters
                without account, nobody enters
    """

    interfaceClass = WebInterface

    def test_security_closed_by_default(self):
        # only the computer itself, and with https when the house can enter
        assert WebInterface().get_url().startswith(f"http://{WEB_LOCAL_ADDRESS}") == True
        assert WebInterface(interfaceIsOpenToTheHouse=True).get_url().startswith("https://") == True

    def test_security_parameters(self):
        interface = self.create_interface()
        assert interface.prepare_directory() == True
        assert set(JsonFileTool.read_json_file(interface.get_data_path(INTERFACE_CHOICES_FILE_NAME))) == {"port", "isOpenToTheHouse", "homeDirectory", "launcherPath", "isSpared"}

    @unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
    def test_security_without_account(self):
        # the first account is never created in a browser: nobody enters, and no password of the house is created
        with mock.patch.dict(os.environ, {"HOME": self.directory, "USERPROFILE": self.directory}):
            interface = self.create_interface(interfaceLauncherPath="", interfacePort=get_free_port())
            assert interface.enable() == True
            visitors = []

            def connect_visitor():
                try:
                    visitors.append(Visitor(interface.interfacePort))
                except OSError:
                    time.sleep(0.1)

                return visitors != []

            assert self.wait_for(connect_visitor, 30) == True

        self.addCleanup(visitors[0].close)
        visitors[0].send(password=TESTED_PASSWORD, userName="tetrew")
        assert visitors[0].receive("reason") == "noAccount"
        assert os.path.exists(interface.get_data_path(WEB_PASSWORD_FILE_NAME)) == False
