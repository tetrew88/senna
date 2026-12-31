"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_launchScenarioAction_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the LaunchScenarioAction

            test list:
                1. a scenario launches another one, in the good order
    """

    def test_functional_launch(self):
        steps = []
        launched = Scenario(scenarioName="lights", scenarioActions=[ScenarioTool.create_wait_action(0.001, "in the launched")], readOnly=False)
        scenario = Scenario(scenarioActions=[ScenarioTool.create_launch_action(launched.uuid, "launch"), ScenarioTool.create_wait_action(0.001, "after")], readOnly=False)

        for followed in (launched, scenario):
            followed.on_action_ended = lambda action, failures: steps.append(action.scenarioActionName)

        assert scenario.run(knownScenarios=[scenario, launched]) == True
        assert steps == ["in the launched", "launch", "after"]