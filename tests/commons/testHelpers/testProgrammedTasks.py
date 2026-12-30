"""
    programmed tasks used by the tests: each test has its own folder

        TestedTaskManager: manager which keeps its events
        ProgrammedTasksTests: class mother of the tests which use real tasks: their actions write their name in calls
"""

"""extra import"""
import os
import tempfile
import threading
from datetime import datetime, timedelta, timezone

"""core imports"""
from globalValues import *
from classes.programmedTasks.dailyProgrammedTask import DailyProgrammedTask
from classes.programmedTasks.intervalProgrammedTask import IntervalProgrammedTask
from classes.programmedTasks.programmedTask import ProgrammedTask
from classes.programmedTasks.programmedTaskManager import ProgrammedTaskManager
from classes.tools.fileTools.jsonFileTool import JsonFileTool

class TestedTaskManager(ProgrammedTaskManager):
    """
        manager which keeps the events in the list events
    """
    # pytest must not take this class for a test
    __test__ = False

    def __init__(self, **values):
        ProgrammedTaskManager.__init__(self, **values)
        self.events = []

    def on_event(self, event):
        self.events.append(event)

    def get_events_names(self):
        """
            method used for get the names of the new events, then forget them

                return:
                    list(str)
        """
        names = [type(event).__name__ for event in self.events]
        self.events.clear()

        return names

class ProgrammedTasksTests:
    """
        class mother of the tests which use real tasks

            actions:
                write: write its parameters in calls
                crash: raise an error whose text is a secret
                wait: wait for the event endRequest, example of long action
    """

    def setUp(self):
        temporaryFolder = tempfile.TemporaryDirectory()
        self.addCleanup(temporaryFolder.cleanup)
        self.directory = temporaryFolder.name
        self.filePath = os.path.join(self.directory, "tasks.json")
        self.calls = []

        # the long actions are always ended at the end of the test
        self.endRequest = threading.Event()
        self.addCleanup(self.endRequest.set)

    def write(self, **parameters):
        self.calls.append(parameters)

    def crash(self):
        raise ZeroDivisionError("valeur-secrete")

    def wait(self):
        self.endRequest.wait(60)

    def create_manager(self, **values):
        """
            method used for create a manager with the 3 actions and an empty file, already loaded

                return:
                    TestedTaskManager
        """
        manager = TestedTaskManager(**{"programmedTasksFilePath": self.filePath, "readOnly": False, **values})
        assert manager.add_action("write", self.write) and manager.add_action("crash", self.crash) and manager.add_action("wait", self.wait)
        manager.load_programmed_tasks()
        manager.events.clear()

        return manager

    def create_task(self, name: str = "shutters", action: str = "write", **values):
        """
            method used for create a task repeated every hour

                return:
                    IntervalProgrammedTask
        """
        return IntervalProgrammedTask(**{"intervalProgrammedTaskSeconds": 3600, "programmedTaskName": name, "programmedTaskAction": action, "readOnly": False, **values})

    def get_due_datetime(self, task: ProgrammedTask, delay: float = 0):
        """
            method used for get the planned datetime of a task, more a delay in seconds

                return:
                    datetime
        """
        return task.programmedTaskNextExecutionDatetime + timedelta(seconds=delay)
