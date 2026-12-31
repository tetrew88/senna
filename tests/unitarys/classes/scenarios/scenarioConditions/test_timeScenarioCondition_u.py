"""extra import"""
import unittest

"""core imports"""
from classes.scenarios.scenarioConditions.timeScenarioCondition import *
from tests.commons.commonClassTests_u import *

class Test_timeScenarioCondition_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the TimeScenarioCondition

            test list:
                creation
                timeScenarioConditionStartHour
                timeScenarioConditionEndHour
                timeScenarioConditionDays
                is_datetime_accepted
                is_fulfilled
                update and from_dict
    """

    coreClass = TimeScenarioCondition

    def setUp(self):
        self.instance = TimeScenarioCondition(timeScenarioConditionStartHour="22:00", timeScenarioConditionEndHour="06:00", timeScenarioConditionDays=[0, 4], scenarioConditionName="night", id=1, readOnly=False)

    def test_creation(self):
        default = TimeScenarioCondition()
        assert isinstance(self.instance, ScenarioCondition)
        assert (default.timeScenarioConditionStartHour, default.timeScenarioConditionEndHour, default.timeScenarioConditionDays) == ("00:00", "00:00", [0, 1, 2, 3, 4, 5, 6])
        assert "timeScenarioConditionStartHour: 22:00" in str(self.instance)

        # a copy is given: the list of the condition does not change without control
        self.instance.timeScenarioConditionDays.append(9)
        assert self.instance.timeScenarioConditionDays == [0, 4]

    def test_timeScenarioConditionStartHour(self):
        self.instance.timeScenarioConditionStartHour = "21:30"
        assert self.instance.timeScenarioConditionStartHour == "21:30"
        assert self.instance.check_timeScenarioConditionStartHour_conformity() == True
        assert self.instance.update({"timeScenarioConditionStartHour": "21:30"}) == True

        for value in ["24:00", "7:00", "12:60", "12:00\n", "", 700, None]:
            with self.assertRaises(TypeError):
                self.instance.timeScenarioConditionStartHour = value
            with self.assertRaises(TypeError):
                type(self.instance)(timeScenarioConditionStartHour=value)

        self.instance._timeScenarioConditionStartHour = ["24:00", "7:00", "12:60", "12:00\n", "", 700, None][0]
        assert self.instance.check_timeScenarioConditionStartHour_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.timeScenarioConditionStartHour = "21:30"

    def test_timeScenarioConditionEndHour(self):
        self.instance.timeScenarioConditionEndHour = "23:59"
        assert self.instance.timeScenarioConditionEndHour == "23:59"
        assert self.instance.check_timeScenarioConditionEndHour_conformity() == True
        assert self.instance.update({"timeScenarioConditionEndHour": "23:59"}) == True

        for value in ["24:00", "7:00", "12:60", "12:00\n", "", 700, None]:
            with self.assertRaises(TypeError):
                self.instance.timeScenarioConditionEndHour = value
            with self.assertRaises(TypeError):
                type(self.instance)(timeScenarioConditionEndHour=value)

        self.instance._timeScenarioConditionEndHour = ["24:00", "7:00", "12:60", "12:00\n", "", 700, None][0]
        assert self.instance.check_timeScenarioConditionEndHour_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.timeScenarioConditionEndHour = "23:59"

    def test_timeScenarioConditionDays(self):
        self.instance.timeScenarioConditionDays = [5, 6]
        assert self.instance.timeScenarioConditionDays == [5, 6]
        assert self.instance.check_timeScenarioConditionDays_conformity() == True
        assert self.instance.update({"timeScenarioConditionDays": [5, 6]}) == True

        for value in [[7], [-1], [1, 1], [True], ["1"], [1.0], "1", 1]:
            with self.assertRaises(TypeError):
                self.instance.timeScenarioConditionDays = value
            with self.assertRaises(TypeError):
                type(self.instance)(timeScenarioConditionDays=value)

        self.instance._timeScenarioConditionDays = [[7], [-1], [1, 1], [True], ["1"], [1.0], "1", 1][0]
        assert self.instance.check_timeScenarioConditionDays_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.timeScenarioConditionDays = [5, 6]

    def test_is_datetime_accepted(self):
        # 2027-01-04 is a monday
        for day, hour, answer in [(4, "21:59", False), (4, "22:00", True), (5, "05:59", True), (5, "06:00", False), (5, "22:00", False), (4, "05:00", False), (9, "03:00", True)]:
            assert self.instance.is_datetime_accepted(datetime.fromisoformat(f"2027-01-0{day}T{hour}:00")) == answer, (day, hour)

        self.instance.timeScenarioConditionStartHour = "08:00"
        self.instance.timeScenarioConditionEndHour = "18:00"
        for day, hour, answer in [(4, "07:59", False), (4, "08:00", True), (4, "17:59", True), (4, "18:00", False), (5, "12:00", False)]:
            assert self.instance.is_datetime_accepted(datetime.fromisoformat(f"2027-01-0{day}T{hour}:00")) == answer, (day, hour)

        # same hours: all the day
        self.instance.timeScenarioConditionEndHour = "08:00"
        assert self.instance.is_datetime_accepted(datetime.fromisoformat("2027-01-04T00:00:00")) == True
        assert self.instance.is_datetime_accepted(datetime.fromisoformat("2027-01-05T09:00:00")) == False

    def test_is_fulfilled(self):
        assert TimeScenarioCondition().is_fulfilled(None, None) == True
        assert TimeScenarioCondition(timeScenarioConditionDays=[]).is_fulfilled(None, None) == False

    def test_update(self):
        assert self.instance.update({"description": "new", "unknownKey": 1}) == True
        assert self.instance.description == "new"
        assert (self.instance.update({"unknownKey": 1}), self.instance.update(None)) == (False, False)

        self.instance.lock()
        assert self.instance.update({"description": "other"}) == False

    def test_from_dict(self):
        other = self.coreClass(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert self.coreClass().from_dict(self.instance.to_dict()) == False