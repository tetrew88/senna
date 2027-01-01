"""extra import"""
import unittest

"""core imports"""
from classes.scenarios.scenario import Scenario
from classes.scenarios.scenarioActions.launchScenarioAction import *
from tests.commons.commonClassTests_u import *

class Test_launchScenarioAction_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the LaunchScenarioAction

            test list:
                creation
                launchScenarioActionScenarioId
                execute
                update and from_dict
                launched scenarios
    """

    coreClass = LaunchScenarioAction

    def setUp(self):
        self.launched = Scenario(scenarioName="launched", readOnly=False)
        self.instance = LaunchScenarioAction(launchScenarioActionScenarioId=self.launched.uuid, id=1, readOnly=False)

    def test_creation(self):
        assert isinstance(self.instance, ScenarioAction)
        assert (LaunchScenarioAction().launchScenarioActionScenarioId, LaunchScenarioAction().isConform) == ("", True)
        assert f"launchScenarioActionScenarioId: {self.launched.uuid}" in str(self.instance)

    def test_launchScenarioActionScenarioId(self):
        self.instance.launchScenarioActionScenarioId = "other"
        assert self.instance.launchScenarioActionScenarioId == "other"
        assert self.instance.check_launchScenarioActionScenarioId_conformity() == True
        assert self.instance.update({"launchScenarioActionScenarioId": "other"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.launchScenarioActionScenarioId = value
            with self.assertRaises(TypeError):
                type(self.instance)(launchScenarioActionScenarioId=value)

        self.instance._launchScenarioActionScenarioId = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_launchScenarioActionScenarioId_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.launchScenarioActionScenarioId = "other"

    def test_execute(self):
        scenario = Scenario(scenarioActions=[self.instance], readOnly=False)

        for prepare, knownScenarios, reasons in [(None, None, ["scenarioNotFound"]), (None, [self.launched], []), ("disable", [self.launched], ["scenarioNotLaunched"])]:
            if prepare is not None:
                getattr(self.launched, prepare)()

            scenario.run(knownScenarios=knownScenarios)
            assert [failure["reason"] for failure in scenario.scenarioLastFailures] == reasons

        assert self.launched.scenarioExecutionsCount == 1

        self.launched.activate()
        assert self.launched.add_action(ScenarioAction()) == True
        assert scenario.run(knownScenarios=[self.launched]) == False
        assert [failure["reason"] for failure in scenario.scenarioLastFailures] == ["scenarioFailed"]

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

    def test_launched_scenarios(self):
        assert self.instance.get_launched_scenarios_ids() == [self.instance.launchScenarioActionScenarioId]
