"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_scenarioAction_s(DevicesTests, unittest.TestCase):
    """
        security testing class of the ScenarioAction

            test list:
                the reason of a failure can not write a false line in a log
                locked action
    """

    def test_security_false_line(self):
        class FalseLine(ScenarioAction):
            def execute(self, scenario, deviceManager):
                return [self.create_failure("ok\n2026-12-31 door closed")]

        scenario = Scenario(scenarioActions=[FalseLine()], readOnly=False)
        assert scenario.run() == False
        assert scenario.scenarioLastFailures[0]["reason"] == "answerNotConform"

    def test_security_locked_action(self):
        action = ScenarioAction(scenarioActionName="lights")
        assert (action.update({"scenarioActionName": "door"}), action.from_dict(ScenarioAction().to_dict()), action.scenarioActionName) == (False, False, "lights")