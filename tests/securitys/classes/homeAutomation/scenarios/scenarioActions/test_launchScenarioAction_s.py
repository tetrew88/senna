"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_launchScenarioAction_s(DevicesTests, unittest.TestCase):
    """
        security testing class of the LaunchScenarioAction

            test list:
                a scenario can not launch itself
    """

    def test_security_itself(self):
        scenario = Scenario(readOnly=False)
        assert scenario.add_action(ScenarioTool.create_launch_action(scenario.uuid)) == True
        assert ScenarioTool.have_loop(scenario, [scenario]) == True
        assert scenario.run(knownScenarios=[scenario]) == False
        assert scenario.scenarioExecutionsCount == 1