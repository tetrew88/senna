"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.programmedTasks.programmedTask import *
from tests.commons.commonClassTests_u import *

NOW = datetime(2026, 12, 30, 21, 0, tzinfo=timezone.utc)
HOUR = timedelta(hours=1)

class HourlyTestTask(ProgrammedTask):
    """
        task planned 1 hour after each execution
    """
    def get_next_execution_datetime(self, afterDatetime):
        return afterDatetime + HOUR


class Test_programmedTask_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTask

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                action parameters
                readonly properties
                datetimes
                check methods
                task without planning
                planning which crashes
                is_due
                is_missed
                start_execution and end_execution
                cancel_execution
                skip_execution
                disabled then activated again
                update
                to_dict and from_dict
                restore_execution_informations
                refusal of the mother
                __str__
    """

    coreClass = ProgrammedTask

    def setUp(self):
        self.instance = ProgrammedTask(programmedTaskName="volets du soir", programmedTaskAction="closeShutters", programmedTaskActionParameters={"floor": 0, "rooms": ["salon"]}, programmedTaskIsCaughtUp=True, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)
        self.task = HourlyTestTask(programmedTaskName="volets", readOnly=False)
        self.task._programmedTaskNextExecutionDatetime = NOW

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "ProgrammedTask"
        assert self.instance.className == "ProgrammedTask"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.programmedTaskName, self.instance.programmedTaskAction, self.instance.programmedTaskIsCaughtUp) == ("volets du soir", "closeShutters", True)

        task = HourlyTestTask()
        assert task.readOnly == True
        assert (task.programmedTaskName, task.programmedTaskAction, task.programmedTaskActionParameters, task.programmedTaskIsCaughtUp) == ("", "", {}, False)
        assert (task.programmedTaskState, task.programmedTaskExecutionsCount, task.programmedTaskLastErrorName, task.programmedTaskLastExecutionDatetime) == ("waiting", 0, "", None)
        assert task.programmedTaskNextExecutionDatetime > datetime.now(timezone.utc)
        assert task.instanceVersion == 1

    def test_creation_with_bad_values(self):
        for values in ({"programmedTaskName": "a\nb"}, {"programmedTaskAction": 1}, {"programmedTaskActionParameters": "bad"}, {"programmedTaskActionParameters": {"function": print}}, {"programmedTaskIsCaughtUp": 1}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                ProgrammedTask(**values)

    def test_static_methods(self):
        for name in ("volets d'été", "a" * 100):
            assert ProgrammedTask.check_name_conformity(name) == True
        for name in ("", " a", "a\n", "a" * 101, 1, None):
            assert ProgrammedTask.check_name_conformity(name) == False

        for parameters in ({}, {"a": 1, "b": [1.5, None, True], "c": {"d": "é"}}):
            assert ProgrammedTask.check_parameters_conformity(parameters) == True
        circular = {}
        circular["self"] = circular
        for parameters in (None, [], {1: "a"}, {"a": (1, 2)}, {"a": print}, {"a": float("nan")}, {"a": float("inf")}, {"a": b"1"}, circular):
            assert ProgrammedTask.check_parameters_conformity(parameters) == False

        assert ProgrammedTask.get_current_datetime(NOW) == NOW
        assert ProgrammedTask.get_current_datetime() - datetime.now(timezone.utc) < timedelta(seconds=5)
        assert ProgrammedTask.get_iso_format(NOW) == "2026-12-30T21:00:00+00:00"
        assert ProgrammedTask.get_iso_format(None) == ""

    def test_properties(self):
        values = [("programmedTaskName", "lumière", "a\nb"), ("programmedTaskAction", "turnOnLight", None), ("programmedTaskActionParameters", {"floor": 1}, {"a": print}), ("programmedTaskIsCaughtUp", False, 0)]

        for name, value, badValue in values:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value
            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            assert getattr(self.instance, name) == value

        assert self.instance.instanceVersion == 5
        self.instance.programmedTaskName = ""
        self.instance.programmedTaskAction = ""
        assert self.instance.isConform == True

        self.instance.lock()
        for name, value, badValue in values:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_action_parameters_are_copied(self):
        parameters = {"rooms": ["salon"]}
        self.instance.programmedTaskActionParameters = parameters
        parameters["rooms"].append("cuisine")
        self.instance.programmedTaskActionParameters["rooms"].append(print)

        assert self.instance.programmedTaskActionParameters == {"rooms": ["salon"]}

    def test_readonly_properties(self):
        for name in ("programmedTaskState", "programmedTaskExecutionsCount", "programmedTaskLastErrorName",
                     "programmedTaskLastExecutionDatetime", "programmedTaskLastExecutionDatetimeIsoFormat", "strProgrammedTaskLastExecutionDatetime",
                     "programmedTaskNextExecutionDatetime", "programmedTaskNextExecutionDatetimeIsoFormat", "strProgrammedTaskNextExecutionDatetime"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 1)

    def test_datetimes(self):
        assert (self.instance.programmedTaskLastExecutionDatetimeIsoFormat, self.instance.strProgrammedTaskLastExecutionDatetime) == ("", "")
        assert (self.instance.programmedTaskNextExecutionDatetimeIsoFormat, self.instance.strProgrammedTaskNextExecutionDatetime) == ("", "")

        self.task.start_execution(NOW)
        assert self.task.programmedTaskLastExecutionDatetimeIsoFormat == "2026-12-30T21:00:00+00:00"
        assert self.task.programmedTaskNextExecutionDatetimeIsoFormat == "2026-12-30T22:00:00+00:00"
        assert self.task.strProgrammedTaskLastExecutionDatetime == MainClass.get_str_datetime(NOW)
        assert self.task.strProgrammedTaskNextExecutionDatetime == MainClass.get_str_datetime(NOW + HOUR)

    def test_check_methods(self):
        for name, badValue in (("programmedTaskName", 1), ("programmedTaskAction", "a\nb"), ("programmedTaskActionParameters", {"a": print}), ("programmedTaskIsCaughtUp", None)):
            value = getattr(self.instance, name)
            assert getattr(self.instance, f"check_{name}_conformity")() == True

            setattr(self.instance, f"_{name}", badValue)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert self.instance.isConform == False
            assert self.instance.to_dict() == {}
            setattr(self.instance, f"_{name}", value)

        for name, badValue in (("State", "unknown"), ("ExecutionsCount", True), ("ExecutionsCount", -1), ("ExecutionsCount", "1"), ("LastErrorName", None), ("LastExecutionDatetime", "2026"), ("NextExecutionDatetime", 1)):
            value = getattr(self.instance, f"programmedTask{name}")
            assert self.instance.check_execution_informations_conformity() == True

            setattr(self.instance, f"_programmedTask{name}", badValue)
            assert self.instance.check_execution_informations_conformity() == False, name
            assert self.instance.isConform == False
            setattr(self.instance, f"_programmedTask{name}", value)

    def test_task_without_planning(self):
        assert self.instance.get_next_execution_datetime(NOW) is None
        assert self.instance.programmedTaskNextExecutionDatetime is None
        assert self.instance.programmedTaskState == "finished"
        assert self.instance.is_due(NOW) == False
        assert self.instance.is_missed(NOW) == False
        assert self.instance.skip_execution(NOW) == False

        # it can still be launched by hand
        assert self.instance.start_execution(NOW) == True
        assert self.instance.end_execution() == True
        assert (self.instance.programmedTaskState, self.instance.programmedTaskExecutionsCount) == ("finished", 1)

    def test_planning_which_crashes(self):
        with mock.patch.object(HourlyTestTask, "get_next_execution_datetime", side_effect=ZeroDivisionError):
            self.task.update_next_execution_datetime()
        assert (self.task.programmedTaskNextExecutionDatetime, self.task.programmedTaskState) == (None, "finished")

        for badValue in ("tomorrow", 5):
            with mock.patch.object(HourlyTestTask, "get_next_execution_datetime", return_value=badValue):
                self.task.update_next_execution_datetime()
            assert self.task.programmedTaskNextExecutionDatetime is None

        # a local datetime is converted
        with mock.patch.object(HourlyTestTask, "get_next_execution_datetime", return_value=datetime(2026, 12, 30, 22, 0)):
            self.task.update_next_execution_datetime()
        assert self.task.programmedTaskNextExecutionDatetime.tzinfo == timezone.utc
        assert self.task.programmedTaskState == "waiting"

    def test_is_due(self):
        assert self.task.is_due(NOW - timedelta(seconds=1)) == False
        assert self.task.is_due(NOW) == True
        assert self.task.is_due(NOW + timedelta(seconds=60)) == True
        assert self.task.is_due(NOW + timedelta(seconds=61)) == False
        self.task.programmedTaskIsCaughtUp = True
        assert self.task.is_due(NOW + HOUR) == True

        self.task._programmedTaskState = "running"
        assert self.task.is_due(NOW) == False
        self.task._programmedTaskState = "crashed"
        assert self.task.is_due(NOW) == True

        self.task._isActive = False
        assert self.task.is_due(NOW) == False
        self.task._isActive = True

        self.task.timeToLive = 1
        self.task._lastModificationDatetime = datetime.now(timezone.utc) - HOUR
        assert self.task.isExpired == True
        assert self.task.is_due(NOW) == False

        # without datetime: the current one
        task = HourlyTestTask(readOnly=False)
        assert task.is_due() == False
        task._programmedTaskNextExecutionDatetime = datetime.now(timezone.utc)
        assert task.is_due() == True

    def test_is_missed(self):
        assert self.task.is_missed(NOW + timedelta(seconds=60)) == False
        assert self.task.is_missed(NOW + timedelta(seconds=61)) == True
        assert self.task.is_missed(NOW - HOUR) == False

        self.task._isActive = False
        assert self.task.is_missed(NOW + HOUR) == False
        self.task._isActive = True
        self.task.programmedTaskIsCaughtUp = True
        assert self.task.is_missed(NOW + HOUR) == False

    def test_start_and_end_execution(self):
        assert self.task.end_execution() == False
        version = self.task.instanceVersion

        assert self.task.start_execution(NOW) == True
        assert (self.task.programmedTaskState, self.task.programmedTaskExecutionsCount) == ("running", 1)
        assert (self.task.programmedTaskLastExecutionDatetime, self.task.programmedTaskNextExecutionDatetime) == (NOW, NOW + HOUR)
        assert self.task.instanceVersion == version + 1
        assert self.task.start_execution(NOW) == False
        assert self.task.programmedTaskExecutionsCount == 1

        assert self.task.end_execution("a\nb") == False
        assert self.task.end_execution(None) == False
        assert self.task.end_execution("ZeroDivisionError") == True
        assert (self.task.programmedTaskState, self.task.programmedTaskLastErrorName) == ("crashed", "ZeroDivisionError")

        # a crash does not stop the task
        assert self.task.is_due(NOW + HOUR) == True
        assert self.task.start_execution(NOW + HOUR) == True
        assert self.task.programmedTaskLastErrorName == ""
        assert self.task.end_execution() == True
        assert (self.task.programmedTaskState, self.task.programmedTaskExecutionsCount) == ("waiting", 2)

        self.task.disable()
        assert self.task.start_execution(NOW) == False
        self.task.activate()
        self.task.start_execution()
        self.task.lock()
        assert self.task.end_execution() == False
        assert self.task.start_execution(NOW) == False

    def test_cancel_execution(self):
        assert self.task.cancel_execution() == False
        self.task.start_execution(NOW)
        assert self.task.cancel_execution() == True
        assert (self.task.programmedTaskState, self.task.programmedTaskNextExecutionDatetime) == ("waiting", NOW + HOUR)

    def test_skip_execution(self):
        # missed execution
        assert self.task.skip_execution(NOW + 5 * HOUR) == True
        assert self.task.programmedTaskNextExecutionDatetime == NOW + 6 * HOUR
        assert self.task.programmedTaskExecutionsCount == 0

        # execution in the future
        assert self.task.skip_execution(NOW) == True
        assert self.task.programmedTaskNextExecutionDatetime == NOW + 7 * HOUR

        self.task.lock()
        assert self.task.skip_execution(NOW) == False

    def test_disabled_then_activated(self):
        self.task.programmedTaskIsCaughtUp = True

        # already active: the planned execution stays
        self.task.isActive = True
        assert self.task.programmedTaskNextExecutionDatetime == NOW

        self.task.disable()
        assert self.task.programmedTaskNextExecutionDatetime == NOW
        self.task._programmedTaskNextExecutionDatetime = datetime(2020, 1, 1, tzinfo=timezone.utc)
        self.task.activate()
        assert self.task.programmedTaskNextExecutionDatetime > datetime.now(timezone.utc)

        with self.assertRaises(TypeError):
            self.task.isActive = 1
        self.task.lock()
        with self.assertRaises(PermissionError):
            self.task.isActive = False

    def test_update(self):
        assert self.instance.update({"programmedTaskName": "a", "programmedTaskAction": "b", "programmedTaskActionParameters": {"c": 1}, "programmedTaskIsCaughtUp": False, "description": "new", "programmedTaskState": "running", "unknown": 1}) == True
        assert (self.instance.programmedTaskName, self.instance.programmedTaskAction, self.instance.programmedTaskActionParameters, self.instance.programmedTaskIsCaughtUp, self.instance.description) == ("a", "b", {"c": 1}, False, "new")
        assert self.instance.programmedTaskState == "finished"

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"programmedTaskIsCaughtUp": "bad"})
        self.instance.lock()
        assert self.instance.update({"programmedTaskName": "a"}) == False

    def test_to_dict_and_from_dict(self):
        self.task.start_execution(NOW)
        self.task.end_execution("KeyError")
        data = self.task.to_dict()
        assert (data["programmedTaskState"], data["programmedTaskExecutionsCount"], data["programmedTaskLastErrorName"]) == ("crashed", 1, "KeyError")

        task = HourlyTestTask(readOnly=False)
        assert task.from_dict(data) == True
        assert task == self.task
        assert task.programmedTaskNextExecutionDatetime == NOW + HOUR
        assert task.programmedTaskLastExecutionDatetime == NOW

        assert task.from_dict({**data, "programmedTaskName": "other", "programmedTaskState": "unknown"}) == False
        assert task.from_dict({**data, "programmedTaskName": "other", "programmedTaskNextExecutionDatetimeIsoFormat": "bad"}) == False
        assert task.from_dict({"programmedTaskName": "other"}) == False
        assert task.from_dict("bad") == False
        assert task == self.task

        task.lock()
        assert task.from_dict(data) == False

    def test_restore_execution_informations(self):
        data = self.instance.to_dict()

        for values in ({"programmedTaskExecutionsCount": "1"}, {"programmedTaskState": []}, {"programmedTaskLastExecutionDatetimeIsoFormat": 5}):
            with self.assertRaises(TypeError):
                ProgrammedTask.__init_from_dict__({**data, **values})
        with self.assertRaises(ValueError):
            ProgrammedTask.__init_from_dict__({**data, "programmedTaskNextExecutionDatetimeIsoFormat": "bad"})

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict({**data, "programmedTaskName": "other"}) == False
        assert self.instance.programmedTaskName == "volets du soir"

    def test__str__(self):
        text = str(self.instance)
        for line in ("programmedTaskName: volets du soir", "programmedTaskAction: closeShutters", "programmedTaskState: finished", "programmedTaskExecutionsCount: 0"):
            assert line in text

        self.instance._programmedTaskName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
