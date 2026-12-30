"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.programmedTasks.intervalProgrammedTask import *
from tests.commons.commonClassTests_u import *

NOW = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)

class Test_intervalProgrammedTask_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the IntervalProgrammedTask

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

    coreClass = IntervalProgrammedTask

    def setUp(self):
        self.instance = IntervalProgrammedTask(intervalProgrammedTaskSeconds=600, intervalProgrammedTaskStartDatetime=NOW, programmedTaskName="temperature", programmedTaskAction="readTemperature", id=1, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.instance, ProgrammedTask)
        assert (self.instance.classType, self.instance.className) == ("IntervalProgrammedTask", "IntervalProgrammedTask")
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.intervalProgrammedTaskSeconds, self.instance.intervalProgrammedTaskStartDatetime, self.instance.instanceVersion) == (600, NOW, 1)
        assert self.instance.intervalProgrammedTaskStartDatetimeIsoFormat == "2026-12-30T12:00:00+00:00"
        assert self.instance.programmedTaskNextExecutionDatetime is not None

        # without start: the first execution is after one interval
        task = IntervalProgrammedTask()
        assert (task.intervalProgrammedTaskSeconds, task.readOnly) == (3600, True)
        assert task.programmedTaskNextExecutionDatetime == task.intervalProgrammedTaskStartDatetime + timedelta(hours=1)

        # start in the future: it is the first execution
        start = datetime.now(timezone.utc) + timedelta(days=3)
        assert IntervalProgrammedTask(intervalProgrammedTaskStartDatetime=start).programmedTaskNextExecutionDatetime == start

    def test_creation_with_bad_values(self):
        for values in ({"intervalProgrammedTaskSeconds": 0}, {"intervalProgrammedTaskSeconds": True}, {"intervalProgrammedTaskStartDatetime": "2026"}, {"programmedTaskName": 1}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                IntervalProgrammedTask(**values)

    def test_properties(self):
        self.instance.intervalProgrammedTaskStartDatetime = NOW + timedelta(minutes=5)
        self.instance.intervalProgrammedTaskSeconds = 60
        assert (self.instance.intervalProgrammedTaskSeconds, self.instance.intervalProgrammedTaskStartDatetime) == (60, NOW + timedelta(minutes=5))
        assert self.instance.instanceVersion == 3

        # a datetime without timezone is in local time
        self.instance.intervalProgrammedTaskStartDatetime = datetime(2026, 12, 30, 12, 0)
        assert self.instance.intervalProgrammedTaskStartDatetime.tzinfo == timezone.utc

        for name, value, badValue in (("intervalProgrammedTaskSeconds", 60, 1.5), ("intervalProgrammedTaskStartDatetime", NOW, "2026")):
            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            self.instance._readOnly = True
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)
            self.instance._readOnly = False

        with self.assertRaises(PermissionError):
            self.instance.intervalProgrammedTaskStartDatetimeIsoFormat = "2026"

    def test_get_next_execution_datetime(self):
        for minutes, awaitedMinutes in ((-5, 0), (0, 10), (3, 10), (10, 20), (95, 100)):
            assert self.instance.get_next_execution_datetime(NOW + timedelta(minutes=minutes)) == NOW + timedelta(minutes=awaitedMinutes)

        # a late execution does not move the next ones
        self.instance.start_execution(NOW + timedelta(minutes=13))
        assert self.instance.programmedTaskNextExecutionDatetime == NOW + timedelta(minutes=20)

    def test_check_methods(self):
        for name, badValue in (("intervalProgrammedTaskSeconds", 0), ("intervalProgrammedTaskStartDatetime", None)):
            value = getattr(self.instance, name)
            assert getattr(self.instance, f"check_{name}_conformity")() == True
            setattr(self.instance, f"_{name}", badValue)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert self.instance.isConform == False
            assert self.instance.to_dict() == {}
            setattr(self.instance, f"_{name}", value)

    def test_update(self):
        assert self.instance.update({"intervalProgrammedTaskSeconds": 30, "intervalProgrammedTaskStartDatetime": NOW + timedelta(days=1), "programmedTaskName": "humidité", "unknown": 1}) == True
        assert (self.instance.intervalProgrammedTaskSeconds, self.instance.intervalProgrammedTaskStartDatetime, self.instance.programmedTaskName) == (30, NOW + timedelta(days=1), "humidité")
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        self.instance.lock()
        assert self.instance.update({"intervalProgrammedTaskSeconds": 60}) == False

    def test_to_dict_and_from_dict(self):
        self.instance.start_execution(NOW)
        self.instance.end_execution()
        data = self.instance.to_dict()

        task = IntervalProgrammedTask(readOnly=False)
        assert task.from_dict(data) == True
        assert task == self.instance
        assert (task.intervalProgrammedTaskStartDatetime, task.programmedTaskNextExecutionDatetime) == (NOW, NOW + timedelta(minutes=10))

        assert task.from_dict({**data, "intervalProgrammedTaskSeconds": 30, "intervalProgrammedTaskStartDatetimeIsoFormat": "bad"}) == False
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
            assert self.instance.from_dict({**data, "intervalProgrammedTaskSeconds": 30}) == False
        assert self.instance.intervalProgrammedTaskSeconds == 600

    def test__str__(self):
        assert "intervalProgrammedTaskSeconds: 600" in str(self.instance)
        self.instance._intervalProgrammedTaskSeconds = 0
        assert str(self.instance) == NOT_CONFORM_TEXT
