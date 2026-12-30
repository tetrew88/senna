"""extra import"""
import os
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessStarted import SennaProcessStarted
from classes.utils.processes.applicationProcess import *
from tests.commons.testHelpers.testApplications import *

class Test_applicationProcess_f(ApplicationTests, unittest.TestCase):
    """
        functional testing class of the ApplicationProcess

            heritage:
                ApplicationTests

            test scenarios:
                1. An application is started, restarted, then stopped correctly
                2. The program of an application is a program of senna, and it can be the target of an event
    """

    def test_scenario_life_of_the_program(self):
        application = self.create_application()
        process = application.applicationProcess
        stoppedPath = application.get_data_path("stopped.txt")

        assert process.start() == True
        firstPid = process.processPid
        self.wait_log(application, "work")

        assert process.restart() == True
        assert process.processPid != firstPid
        assert os.path.exists(stoppedPath) == True
        os.unlink(stoppedPath)
        assert self.wait_until(lambda: self.read_log(application).count("work") >= 2) == True

        assert process.stop() == True
        assert os.path.exists(stoppedPath) == True
        assert process.processExitCode == 0
        assert os.listdir(os.path.dirname(stoppedPath)).count(APPLICATION_STOP_FILE_NAME) == 0

    def test_scenario_program_of_senna(self):
        process = self.create_application().applicationProcess
        assert process.start() == True
        assert ProcessTool.is_senna_process(process.processPid, process.processIdentity) == True
        assert process.sennaProcessStarterName == ProcessTool.get_senna_program_name()

        event = SennaProcessStarted(readOnly=False)
        assert event.set_target_from_instance(process) == True
        assert event.targetProcessPid == process.processPid
        assert process.kill() == True
