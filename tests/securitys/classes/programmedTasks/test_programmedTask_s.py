"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone

"""core imports"""
from classes.programmedTasks.programmedTask import *

class Test_programmedTask_s(unittest.TestCase):
    """
        security testing class of the ProgrammedTask

            test list:
                a locked task does not change
                a falsified data does not create a task
                a function can not be hidden in the parameters
                a name can not write a false line in the logs
    """

    def setUp(self):
        self.task = ProgrammedTask(programmedTaskName="volets", programmedTaskAction="closeShutters", programmedTaskActionParameters={"rooms": ["salon"]})

    def test_security_locked_task(self):
        checksum = self.task.checksum
        currentDatetime = datetime(2026, 12, 30, tzinfo=timezone.utc)

        with self.assertRaises(PermissionError):
            self.task.programmedTaskAction = "openDoor"
        self.task.programmedTaskActionParameters["rooms"].append("garage")

        assert self.task.update({"programmedTaskAction": "openDoor"}) == False
        assert self.task.start_execution(currentDatetime) == False
        assert self.task.end_execution() == False
        assert self.task.skip_execution(currentDatetime) == False
        assert self.task.checksum == checksum

    def test_security_falsified_data(self):
        data = self.task.to_dict()

        for values in ({"programmedTaskState": "hacked"}, {"programmedTaskExecutionsCount": -5}, {"programmedTaskActionParameters": "rm -rf"}, {"programmedTaskAction": 5},
                       {"programmedTaskLastErrorName": "a\nb"}, {"programmedTaskNextExecutionDatetimeIsoFormat": None}, {"programmedTaskNextExecutionDatetimeIsoFormat": "9999-12-31T23:59:59-20:00"}):
            with self.assertRaises((TypeError, ValueError)):
                ProgrammedTask.__init_from_dict__({**data, **values})

        for name in ("programmedTaskState", "programmedTaskNextExecutionDatetimeIsoFormat", "programmedTaskAction"):
            with self.assertRaises(KeyError):
                ProgrammedTask.__init_from_dict__({key: value for key, value in data.items() if key != name})

    def test_security_function_in_the_parameters(self):
        for value in (print, eval, ProgrammedTask, object(), {1, 2}):
            with self.assertRaises(TypeError):
                ProgrammedTask(programmedTaskActionParameters={"value": [value]})

    def test_security_false_line_in_the_logs(self):
        for name in ("volets\n2026-12-30 INFO porte fermée", "volets\r", "volets\x1b[2J", "a" * 10000):
            with self.assertRaises(TypeError):
                ProgrammedTask(programmedTaskName=name)
            with self.assertRaises(TypeError):
                ProgrammedTask(programmedTaskAction=name)
