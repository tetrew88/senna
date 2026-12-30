"""extra import"""
import time
import unittest

"""core imports"""
from classes.monitors.programmedTaskMonitor import *
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from tests.commons.testHelpers.testProgrammedTasks import *

class Test_programmedTaskMonitor_f(ProgrammedTasksTests, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitor

            heritage:
                ProgrammedTasksTests

            test scenarios:
                1. In the background: a task crashes each second, the user repairs it
    """

    def wait_until(self, condition, timeout: float = 60):
        """
            method used for wait until a condition is true
        """
        startTime = time.monotonic()

        while condition() == False and time.monotonic() - startTime < timeout:
            time.sleep(0.02)

        return condition()

    def test_scenario_repaired_task(self):
        manager = self.create_manager()
        self.addCleanup(manager.stop)
        assert manager.add_programmed_task(self.create_task(action="crash", intervalProgrammedTaskSeconds=1)) == True
        names = []

        class HomeMonitor(ProgrammedTaskMonitor):
            """
                example of program: it only writes what happens
            """
            def on_event(self, event):
                names.append(type(event).__name__)

        monitor = HomeMonitor(monitorName="tasks", monitorInterval=0.05, logFilePath=os.path.join(self.directory, "logs", "monitor.log"), readOnly=False)
        self.addCleanup(monitor.stop)
        assert monitor.set_programmed_task_manager(manager) == True
        assert manager.start() == monitor.start() == True
        assert self.wait_until(lambda: monitor.get_problems() == {"shutters": "crashed"}) == True

        # the monitor never acts alone: the task is still launched
        assert manager.update_programmed_task("shutters", {"programmedTaskAction": "write"}) == True
        assert self.wait_until(lambda: "ProgrammedTaskRecovered" in names) == True
        assert monitor.stop() == manager.stop(30) == True
        assert names == ["ProgrammedTaskMonitorStarted", "ProgrammedTaskCrashedRepeatedly", "ProgrammedTaskRecovered", "ProgrammedTaskMonitorStopped"]

        text = LogFileTool.read_file(monitor.logFilePath)
        for line in ["programmed task crashed repeatedly: shutters (ZeroDivisionError)", "programmed task recovered: shutters (crashed)"]:
            assert line in text, line
