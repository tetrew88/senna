"""extra import"""
import os
import unittest
from unittest import mock

"""core imports"""
from classes.applications.application import *
from classes.events.applicationEvents.applicationOperationEvents.applicationCrashed import ApplicationCrashed
from classes.events.event import Event
from classes.monitors.processMonitor import ProcessMonitor
from classes.registries.classRegistry import ClassRegistry
from tests.commons.testHelpers.testApplications import *

class Test_application_f(ApplicationTests, unittest.TestCase):
    """
        functional testing class of the Application

            heritage:
                ApplicationTests

            test scenarios:
                1. The user finds its applications, authorizes them, and those which start with senna are started
                2. An application crashes: senna continues, and an event tells it to another program
                3. A monitor starts again an application which crashed, but not an application stopped by the user
                4. senna is started again: it finds the applications in progress, and it stops them
                5. An application crashed while senna was not there
                6. The informations of an application are saved, then loaded
    """

    def test_scenario_applications_of_the_user(self):
        self.create_folder("clock", startsWithSenna=True)
        self.create_folder("weather")
        applications = [Application.__init_from_directory__(path, readOnly=False) for path in ApplicationTool.find_applications(self.applicationsDirectory)]

        for application in applications:
            self.addCleanup(self.kill_application, application)
            assert application.is_authorized() == False
            assert application.authorize() == True
            if application.applicationStartsWithSenna:
                assert application.start() == True

        assert [application.get_state() for application in applications] == ["running", "stopped"]
        self.wait_log(applications[0], "work")
        assert applications[0].stop() == True
        assert os.path.exists(applications[0].get_data_path("stopped.txt")) == True

        # the application did not lose its authorization by working
        assert applications[0].is_authorized() == True

    def test_scenario_crash(self):
        application = self.create_application(code=FAILING_CODE)
        assert application.start() == True
        assert self.wait_until(lambda: application.get_state() == "crashed") == True
        assert "test crash" in self.read_log(application)

        event = ApplicationCrashed(exitCode=application.applicationProcess.processExitCode, readOnly=False)
        assert event.set_target_from_application(application) == True
        received = ClassRegistry().create_instance_from_dict(event.to_dict(), "ApplicationCrashed", awaitedClass=Event)
        assert (received.targetApplicationName, received.targetApplicationState, received.exitCode) == ("weather", "crashed", 1)

        # the message of the user stays in the log of the application
        assert "test crash" not in event.to_json()

    def test_scenario_monitor(self):
        application = self.create_application()
        monitor = ProcessMonitor(monitorInterval=0.2, readOnly=False)
        assert application.watch(monitor) == True
        assert monitor.start() == True
        self.addCleanup(monitor.stop)
        self.wait_log(application, "work")
        firstPid = application.applicationProcess.processPid

        # crash: the program is killed by somebody else
        assert ProcessTool.kill_process(firstPid) == True
        assert self.wait_until(lambda: application.get_state() == "running" and application.applicationProcess.processPid != firstPid) == True
        assert self.wait_until(lambda: self.read_log(application).count("work") >= 2) == True

        checksCount = monitor.monitorCheckCount
        assert application.stop() == True
        assert self.wait_until(lambda: monitor.monitorCheckCount > checksCount + 2) == True
        assert application.get_state() == "stopped"
        assert monitor.get_process_state("weather") == "stopped"

    def test_scenario_senna_started_again(self):
        first = self.create_application()
        assert first.start() == True
        self.wait_log(first, "work")

        # new instance: like after a new start of senna
        second = Application.__init_from_directory__(first.applicationDirectory, readOnly=False)
        assert second.get_state() == "running"
        assert second.start() == False
        monitor = ProcessMonitor(readOnly=False)
        assert second.watch(monitor) == True
        assert monitor.get_process_state("weather") == "running"

        assert second.stop() == True
        assert second.applicationState == "stopped"
        assert first.get_state() == "stopped"

    def test_scenario_crash_without_senna(self):
        first = self.create_application()
        assert first.start() == True
        self.wait_log(first, "work")
        second = Application.__init_from_directory__(first.applicationDirectory, readOnly=False)
        assert second.get_state() == "running"

        # exit code unknown for the new senna
        with mock.patch.object(ProcessTool, "get_process_exit_code", return_value=None):
            assert ProcessTool.kill_process(first.applicationProcess.processPid) == True
            # in a virtual environment of Windows, the real python ends just after its parent
            assert self.wait_until(lambda: second.get_state() == "crashed") == True

    def test_scenario_saved_application(self):
        application = self.create_application(author="tetrew")
        assert application.start() == True
        self.wait_log(application, "work")
        loaded = Application.__init_from_json__(application.to_json())
        assert loaded == application
        assert loaded.applicationState == "running"
        assert loaded.applicationName == "weather"

        clone = application.clone(readOnly=False)
        assert clone.get_state() == "running"
        assert clone.stop() == True
