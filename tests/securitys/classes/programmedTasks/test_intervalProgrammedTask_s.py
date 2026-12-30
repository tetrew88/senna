"""extra import"""
import unittest

"""core imports"""
from classes.programmedTasks.intervalProgrammedTask import *

class Test_intervalProgrammedTask_s(unittest.TestCase):
    """
        security testing class of the IntervalProgrammedTask

            test list:
                a locked task does not change
                a falsified data does not create a task and does not change a task
    """

    def setUp(self):
        self.task = IntervalProgrammedTask(intervalProgrammedTaskSeconds=600, programmedTaskAction="closeShutters")

    def test_security_locked_task(self):
        checksum = self.task.checksum

        with self.assertRaises(PermissionError):
            self.task.intervalProgrammedTaskSeconds = 1
        assert self.task.update({"intervalProgrammedTaskSeconds": 1}) == False
        assert self.task.from_dict(self.task.to_dict()) == False
        assert self.task.checksum == checksum

    def test_security_falsified_data(self):
        data = self.task.to_dict()
        task = IntervalProgrammedTask(intervalProgrammedTaskSeconds=1, readOnly=False)
        checksum = task.checksum

        for value in (None, 0, -60, True, 0.001, "60", float("inf"), 10 ** 30):
            with self.assertRaises(TypeError):
                IntervalProgrammedTask.__init_from_dict__({**data, "intervalProgrammedTaskSeconds": value})
            assert task.from_dict({**data, "intervalProgrammedTaskSeconds": value}) == False
            assert task.checksum == checksum
