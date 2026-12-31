"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_waitScenarioAction_s(DevicesTests, unittest.TestCase):
    """
        security testing class of the WaitScenarioAction

            test list:
                a saved duration changed by hand can not block the scenario
    """

    def test_security_changed_duration(self):
        record = ScenarioTool.get_action_record(ScenarioTool.create_wait_action(1))

        for duration in (-5, 10 ** 12, "1", None):
            record["actionData"]["waitScenarioActionDuration"] = duration
            record["actionClassesNames"] = ["WaitScenarioAction"]
            assert ScenarioTool.build_action(record) is None