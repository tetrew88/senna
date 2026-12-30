"""extra import"""
import unittest

"""core imports"""
from classes.programmedTasks.dailyProgrammedTask import *

class Test_dailyProgrammedTask_s(unittest.TestCase):
    """
        security testing class of the DailyProgrammedTask

            test list:
                a locked task does not change
                a falsified data does not create a task and does not change a task
    """

    def setUp(self):
        self.task = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", programmedTaskAction="closeShutters")

    def test_security_locked_task(self):
        checksum = self.task.checksum

        with self.assertRaises(PermissionError):
            self.task.dailyProgrammedTaskTime = "03:00"
        assert self.task.update({"dailyProgrammedTaskTime": "03:00"}) == False
        assert self.task.from_dict(self.task.to_dict()) == False
        assert self.task.checksum == checksum

    def test_security_falsified_data(self):
        data = self.task.to_dict()
        task = DailyProgrammedTask(dailyProgrammedTaskTime="03:00", readOnly=False)
        checksum = task.checksum

        for value in (None, 22, "25:00", "22:00\n", "", True):
            with self.assertRaises(TypeError):
                DailyProgrammedTask.__init_from_dict__({**data, "dailyProgrammedTaskTime": value})
            assert task.from_dict({**data, "dailyProgrammedTaskTime": value}) == False
            assert task.checksum == checksum
