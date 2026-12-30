"""extra import"""
import os
import unittest

"""core imports"""
from classes.monitors.applicationMonitor import *
from tests.commons.testHelpers.testApplications import *

class Test_applicationMonitor_f(ApplicationTests, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitor

            heritage:
                ApplicationTests

            test scenarios:
                1. In the background: the user copies an application, authorizes it, it crashes, it is started again, all is in the log
                2. senna ends then starts again: the application continued and it is watched again
    """

    def test_scenario_life_of_an_application(self):
        class HomeMonitor(ApplicationMonitor):
            """
                example of program: the user accepts immediately the new applications
            """
            def on_event(self, event):
                if isinstance(event, ApplicationDiscovered):
                    name = event.targetApplicationName
                    self.authorize_application(name, self.get_application(name).applicationChecksum)

        monitor = HomeMonitor(monitorName="home", applicationsDirectory=self.applicationsDirectory, monitorInterval=0.05,
                              logFilePath=os.path.join(self.directory, "logs", "monitor.log"), readOnly=False)
        self.addCleanup(monitor.stop)
        assert monitor.start() == True
        path = self.create_folder("weather", startsWithSenna=True)
        self.addCleanup(lambda: monitor.get_application("weather").applicationProcess.kill())
        assert self.wait_until(lambda: monitor.get_process_state("weather") == PROCESS_RUNNING) == True

        application = monitor.get_application("weather")
        self.wait_log(application, "work")
        oldPid = application.applicationProcess.processPid
        assert ProcessTool.kill_process(oldPid) == True
        assert self.wait_until(lambda: application.applicationProcess.processPid not in (oldPid, UNKNOWN_PROCESS_PID) and monitor.monitorRunningProcessCount == 1) == True

        assert monitor.stop_application("weather", 30) == True
        assert os.path.exists(os.path.join(path, "data", "stopped.txt")) == True
        assert monitor.stop() == True

        assert [entry["message"].split(" (")[0] for entry in LogFileTool.read_log_entries(monitor.logFilePath)] == [
            "application monitor started", "application discovered: weather", "application authorized: weather",
            "application registered: weather", "application started: weather", "application crashed: weather",
            "application restarted: weather", "application stopped: weather", "application monitor stopped"
        ]

    def test_scenario_senna_starts_again(self):
        path = self.create_folder("weather", startsWithSenna=True)
        assert ApplicationTool.authorize_application(path, ApplicationTool.get_application_checksum(path)) == True
        firstMonitor = ApplicationMonitor(applicationsDirectory=self.applicationsDirectory, readOnly=False)
        assert firstMonitor.check() == True
        process = firstMonitor.get_process("weather")
        self.addCleanup(process.kill)
        self.wait_log(firstMonitor.get_application("weather"), "work")

        # the new senna loads its settings: no second copy is started
        secondMonitor = ApplicationMonitor.__init_from_json__(firstMonitor.to_json())
        assert secondMonitor.get_application_names() == []
        assert secondMonitor.check() == True
        assert self.is_same_program(secondMonitor.get_process("weather").processPid, process.processPid) == True
        assert secondMonitor.get_process_state("weather") == PROCESS_RUNNING

        assert secondMonitor.stop_application("weather", 30) == True
        assert ProcessTool.process_exists(process.processPid, process.processIdentity) == False
