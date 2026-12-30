"""extra import"""
import unittest

"""core imports"""
from classes.monitors.programmedTaskMonitor import *
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from tests.commons.testHelpers.testProgrammedTasks import *

class Test_programmedTaskMonitor_s(ProgrammedTasksTests, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitor

            heritage:
                ProgrammedTasksTests

            test scenarios:
                1. The monitor never changes, launches or stops a task
                2. The parameters of an action and the text of its error are never in the log or the events
                3. Tasks added and removed by another thread during the checks
    """

    def setUp(self):
        ProgrammedTasksTests.setUp(self)
        self.events = []
        self.manager = self.create_manager()
        self.monitor = ProgrammedTaskMonitor(monitorInterval=0.01, logFilePath=os.path.join(self.directory, "monitor.log"), readOnly=False)
        self.monitor.on_event = self.events.append
        assert self.monitor.set_programmed_task_manager(self.manager) == True
        self.addCleanup(self.monitor.stop)

    def test_security_read_only(self):
        task = self.create_task()
        self.manager.add_programmed_task(task)
        task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc) - timedelta(hours=2)
        self.manager._crashesCounts["shutters"] = 10
        before = task.to_dict()

        for number in range(5):
            assert self.monitor.check() == False
        assert (task.to_dict(), self.calls, self.manager.programmedTasksNames) == (before, [], ["shutters"])

    def test_security_secrets(self):
        self.manager.add_programmed_task(self.create_task(action="crash", description="compte-secret", extraData={"token": "jeton-secret"}))

        for number in range(3):
            assert self.manager.run_programmed_task("shutters") == self.manager.wait_executions(30) == True
        assert self.monitor.check() == False
        texts = [LogFileTool.read_file(self.monitor.logFilePath), *[event.to_json() for event in self.events]]
        assert len(texts) == 2

        for secret in ["valeur-secrete", "jeton-secret", "compte-secret"]:
            for text in texts:
                assert secret not in text

    def test_security_several_threads(self):
        assert self.monitor.start() == True

        for number in range(30):
            assert self.manager.add_programmed_task(self.create_task(f"task {number}")) == True
            assert self.manager.run_programmed_task(f"task {number}") == True
            assert self.manager.remove_programmed_task(f"task {number}") == True
        assert self.manager.wait_executions(30) == self.monitor.stop(30) == True
        assert [type(event).__name__ for event in self.events] == ["ProgrammedTaskMonitorStarted", "ProgrammedTaskMonitorStopped"]
