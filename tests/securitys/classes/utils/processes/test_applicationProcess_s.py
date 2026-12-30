"""extra import"""
import os
import unittest

"""core imports"""
from classes.monitors.processMonitor import ProcessMonitor
from classes.utils.processes.applicationProcess import *
from tests.commons.testHelpers.testApplications import *

class Test_applicationProcess_s(ApplicationTests, unittest.TestCase):
    """
        security testing class of the ApplicationProcess

            heritage:
                ApplicationTests

            test scenarios:
                1. A monitor can not start an application which is not authorized
                2. A changed application is not started again, and the program in progress is not stopped
                3. A command chosen by somebody else is never executed
    """

    def test_security_monitor(self):
        application = self.create_application(isAuthorized=False)
        monitor = ProcessMonitor(maxProcessRestarts=1, readOnly=False)
        assert monitor.add_process("weather", application.applicationProcess) == True

        for number in range(3):
            assert monitor.check() == False
        assert monitor.get_process_state("weather") == "abandoned"
        assert application.get_state() == "stopped"
        assert os.path.exists(application.get_data_path("")) == False

    def test_security_changed_application(self):
        application = self.create_application()
        process = application.applicationProcess
        assert process.start() == True
        self.wait_log(application, "work")

        self.write_file(os.path.join(application.applicationDirectory, "main.py"), "bad code")
        assert process.restart() == False
        assert process.refresh() == True
        assert process.processIsRunning == True
        assert process.stop() == True
        assert process.start() == False

    def test_security_command(self):
        proof = os.path.join(self.directory, "executed.txt")
        process = self.create_application().applicationProcess
        process.processCommand = [ProcessTool.get_python_path(), "-c", f"open({proof!r}, 'w').close()"]

        assert process.start() == True
        assert process.processCommand[1] == ApplicationTool.get_launcher_path()
        assert process.stop(forceStop=True) == True
        assert os.path.exists(proof) == False
