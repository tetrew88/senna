"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.utils.processes.applicationProcess import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testApplications import *

class Test_applicationProcess_u(CommonClassTests_u, ApplicationTests, unittest.TestCase):
    """
        testing class of the ApplicationProcess

            heritage:
                CommonClassTests_u
                ApplicationTests

            test list (in addition to the inherited tests):
                class conformity
                creation
                application state
                start refused
                stop without data folder
                stop refused by the application
                refresh
                locked class
    """

    coreClass = ApplicationProcess

    def setUp(self):
        ApplicationTests.setUp(self)
        self.instance = ApplicationProcess(processPid=ProcessTool.get_current_process_pid(), id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, SennaProcess)
        assert (self.instance.classType, self.instance.className) == ("ApplicationProcess", "ApplicationProcess")
        assert self.instance.isConform == True

    def test_creation(self):
        process = ApplicationProcess(processDirectory="weather")
        assert process.readOnly == True
        assert (process.processPid, process.processCommand, process.processDirectory) == (UNKNOWN_PROCESS_PID, [], "weather")
        assert process.description == "instance of application process"

        with self.assertRaises(TypeError):
            ApplicationProcess(processDirectory=1)

    def test_application_state(self):
        process = ApplicationProcess(processDirectory=self.create_folder(), readOnly=False)
        assert process.get_application_state() == "stopped"
        assert self.instance.get_application_state() == "running"

        process._processPid = 4242
        process._processIdentity = "identity"

        for exitCode, state in [(0, "stopped"), (1, "crashed"), (-9, "crashed"), (None, "stopped")]:
            process._processExitCode = exitCode
            assert process.get_application_state() == state, exitCode

        # exit code unknown: the application did not write its normal end
        ApplicationTool.write_process_record(process.processDirectory, APPLICATION_RUNNING_FILE_NAME, 4242, "identity")
        assert process.get_application_state() == "crashed"

        # program killed by senna
        process._stoppedIdentity = "identity"
        process._processExitCode = -9
        assert process.get_application_state() == "stopped"

    def test_start_refused(self):
        process = ApplicationProcess(processDirectory=self.create_folder(), readOnly=False)
        assert process.start() == False
        assert process.restart() == False
        assert process.processPid == UNKNOWN_PROCESS_PID

        with mock.patch.object(ApplicationTool, "is_application_authorized", return_value=True), mock.patch.object(ApplicationTool, "get_application_command", return_value=[]):
            assert process.start() == False

        # nothing to stop
        assert process.stop() == False
        assert process.kill() == False

    def test_stop_without_data_folder(self):
        application = self.create_application()
        process = application.applicationProcess
        assert process.start() == True

        with mock.patch.object(ApplicationTool, "ask_application_to_stop", return_value=False):
            assert process.stop(forceStop=True) == True
        assert process.processIsRunning == False
        assert process.get_application_state() == "stopped"

    def test_stop_refused_by_the_application(self):
        application = self.create_application(code="from classes.applications.application import Application\nimport time\nclass Deaf(Application):\n    def on_start(self):\n        self.write_log('deaf')\n        time.sleep(60)\n")
        process = application.applicationProcess
        assert process.start() == True
        self.wait_log(application, "deaf")

        assert process.stop(timeout=0.2) == False
        assert process.get_application_state() == "running"
        assert process.stop(timeout=0.2, forceStop="bad") == False
        with mock.patch.object(ProcessTool, "wait_process", side_effect=[False, True]):
            assert process.stop(forceStop=True) == True
        assert self.wait_until(lambda: process.refresh() and process.processIsRunning == False) == True
        assert process.get_application_state() == "stopped"
        assert process.refresh() == True

    def test_refresh(self):
        application = self.create_application()
        assert application.start() == True
        self.wait_log(application, "work")

        # another instance finds the program
        process = ApplicationProcess(processDirectory=application.applicationDirectory, readOnly=False)
        assert process.processIsRunning == False
        assert process.refresh() == True
        assert process.processIsRunning == True
        assert process.processDirectory == application.applicationDirectory
        assert process.start() == False

        assert ApplicationProcess(processDirectory=self.create_folder("clock"), readOnly=False).refresh() == False

    def test_locked_class(self):
        application = self.create_application()
        process = ApplicationProcess(processDirectory=application.applicationDirectory)
        assert (process.refresh(), process.start(), process.stop(), process.kill(), process.restart()) == (False, False, False, False, False)
