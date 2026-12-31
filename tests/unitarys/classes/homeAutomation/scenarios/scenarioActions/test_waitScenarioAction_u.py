"""extra import"""
import time
import unittest

"""core imports"""
from classes.homeAutomation.scenarios.scenario import Scenario
from classes.homeAutomation.scenarios.scenarioActions.waitScenarioAction import *
from tests.commons.commonClassTests_u import *

class Test_waitScenarioAction_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the WaitScenarioAction

            test list:
                creation
                waitScenarioActionDuration
                execute
                update and from_dict
    """

    coreClass = WaitScenarioAction

    def setUp(self):
        self.instance = WaitScenarioAction(waitScenarioActionDuration=0.05, scenarioActionName="pause", id=1, readOnly=False)

    def test_creation(self):
        assert isinstance(self.instance, ScenarioAction)
        assert (WaitScenarioAction().waitScenarioActionDuration, WaitScenarioAction(waitScenarioActionDuration=86400).waitScenarioActionDuration) == (1.0, 86400.0)
        assert type(WaitScenarioAction(waitScenarioActionDuration=2).waitScenarioActionDuration) is float
        assert "waitScenarioActionDuration: 0.05" in str(self.instance)

    def test_waitScenarioActionDuration(self):
        self.instance.waitScenarioActionDuration = 120.0
        assert self.instance.waitScenarioActionDuration == 120.0
        assert self.instance.check_waitScenarioActionDuration_conformity() == True
        assert self.instance.update({"waitScenarioActionDuration": 120.0}) == True

        for value in [0, -1, 86401, True, float("nan"), float("inf"), "1", None]:
            with self.assertRaises(TypeError):
                self.instance.waitScenarioActionDuration = value
            with self.assertRaises(TypeError):
                type(self.instance)(waitScenarioActionDuration=value)

        self.instance._waitScenarioActionDuration = [0, -1, 86401, True, float("nan"), float("inf"), "1", None][0]
        assert self.instance.check_waitScenarioActionDuration_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.waitScenarioActionDuration = 120.0

    def test_execute(self):
        scenario = Scenario(readOnly=False)
        start = time.monotonic()
        assert self.instance.execute(scenario, None) == []
        assert time.monotonic() - start >= 0.04

        # a stopped scenario does not wait
        scenario.get_stop_event().set()
        self.instance.waitScenarioActionDuration = 60
        start = time.monotonic()
        assert self.instance.execute(scenario, None) == []
        assert time.monotonic() - start < 30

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