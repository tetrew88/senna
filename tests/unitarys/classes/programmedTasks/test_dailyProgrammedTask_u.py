"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.programmedTasks.dailyProgrammedTask import *
from tests.commons.commonClassTests_u import *

NOW = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)

class Test_dailyProgrammedTask_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the DailyProgrammedTask

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                properties
                get_next_execution_datetime
                check methods
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = DailyProgrammedTask

    def setUp(self):
        self.instance = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", programmedTaskName="volets du soir", programmedTaskAction="closeShutters", id=1, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.instance, ProgrammedTask)
        assert (self.instance.classType, self.instance.className) == ("DailyProgrammedTask", "DailyProgrammedTask")
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.dailyProgrammedTaskTime, self.instance.programmedTaskState, self.instance.instanceVersion) == ("22:00", "waiting", 1)
        assert timedelta(0) < self.instance.programmedTaskNextExecutionDatetime - datetime.now(timezone.utc) <= timedelta(hours=25)
        assert "22:00:00" in self.instance.strProgrammedTaskNextExecutionDatetime

        task = DailyProgrammedTask()
        assert (task.dailyProgrammedTaskTime, task.readOnly) == ("00:00", True)

    def test_creation_with_bad_values(self):
        for values in ({"dailyProgrammedTaskTime": "24:00"}, {"dailyProgrammedTaskTime": None}, {"programmedTaskName": 1}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                DailyProgrammedTask(**values)

    def test_properties(self):
        self.instance.dailyProgrammedTaskTime = "07:30"
        assert self.instance.dailyProgrammedTaskTime == "07:30"
        assert "07:30:00" in self.instance.strProgrammedTaskNextExecutionDatetime
        assert self.instance.instanceVersion == 2

        with self.assertRaises(TypeError):
            self.instance.dailyProgrammedTaskTime = "7h30"
        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.dailyProgrammedTaskTime = "08:00"
        assert self.instance.dailyProgrammedTaskTime == "07:30"

    def test_get_next_execution_datetime(self):
        nextExecution = self.instance.get_next_execution_datetime(NOW)
        assert TimeTool.normalize_datetime(nextExecution).strftime("%H:%M:%S") == "22:00:00"
        assert timedelta(0) < nextExecution - NOW <= timedelta(days=1)

        # always after the given datetime
        assert self.instance.get_next_execution_datetime(nextExecution) == nextExecution + timedelta(days=1)

    def test_check_methods(self):
        assert self.instance.check_dailyProgrammedTaskTime_conformity() == True
        self.instance._dailyProgrammedTaskTime = "bad"
        assert self.instance.check_dailyProgrammedTaskTime_conformity() == False
        assert self.instance.isConform == False
        assert self.instance.to_dict() == {}

    def test_update(self):
        assert self.instance.update({"dailyProgrammedTaskTime": "06:00", "programmedTaskName": "réveil", "unknown": 1}) == True
        assert (self.instance.dailyProgrammedTaskTime, self.instance.programmedTaskName) == ("06:00", "réveil")
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        self.instance.lock()
        assert self.instance.update({"dailyProgrammedTaskTime": "07:00"}) == False

    def test_to_dict_and_from_dict(self):
        self.instance.start_execution(NOW)
        self.instance.end_execution()
        data = self.instance.to_dict()
        assert data["dailyProgrammedTaskTime"] == "22:00"

        task = DailyProgrammedTask(readOnly=False)
        assert task.from_dict(data) == True
        assert task == self.instance
        assert task.programmedTaskNextExecutionDatetime == self.instance.programmedTaskNextExecutionDatetime
        assert task.programmedTaskNextExecutionDatetime == self.instance.get_next_execution_datetime(NOW)

        assert task.from_dict({**data, "dailyProgrammedTaskTime": "07:00", "id": "bad"}) == False
        assert task.from_dict({}) == False
        assert task.from_dict("bad") == False
        assert task == self.instance
        task.lock()
        assert task.from_dict(data) == False

    def test_refusal_of_the_mother(self):
        with mock.patch.object(ProgrammedTask, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        data = self.instance.to_dict()
        with mock.patch.object(ProgrammedTask, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "dailyProgrammedTaskTime": "07:00"}) == False
        assert self.instance.dailyProgrammedTaskTime == "22:00"

    def test__str__(self):
        assert "dailyProgrammedTaskTime: 22:00" in str(self.instance)
        self.instance._dailyProgrammedTaskTime = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
