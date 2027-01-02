"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.interfaces.interface import *
from tests.commons.testHelpers.testInterfaces import *

class Test_interface_s(InterfacesTests, unittest.TestCase):
    """
        security testing class of the Interface

            heritage:
                InterfacesTests

            test list:
                a program which does not want to stop is stopped
                the folders are never in an event
                a false running file never stops another program
    """

    def test_security_stubborn_program(self):
        interface = self.create_interface(STUBBORN_LAUNCHER)
        assert interface.enable() == True
        process = interface.get_process()
        assert interface.disable(0.3) == True
        assert process.processIsRunning == False

    def test_security_folders(self):
        interface = self.create_interface(interfaceDirectory=os.path.join(self.directory, "compte-secret"))
        interface.extraData = {"token": "jeton-secret"}
        assert interface.enable() == interface.disable() == True

        for event in self.receivedEvents:
            assert "secret" not in str(event)

    def test_security_false_running_file(self):
        interface = self.create_interface()
        interface.prepare_directory()

        # the number of this program, with a false identity: it is not the interface
        ApplicationTool.write_running_file(interface.interfaceDirectory)
        record = ApplicationTool.read_process_record(interface.interfaceDirectory, APPLICATION_RUNNING_FILE_NAME)
        assert record["pid"] == os.getpid()

        with mock.patch.object(ApplicationTool, "read_process_record", return_value=record | {"identity": "false"}):
            assert interface.create_process([ProcessTool.get_python_path()]).processIsRunning == False
