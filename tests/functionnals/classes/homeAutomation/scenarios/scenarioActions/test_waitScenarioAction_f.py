"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_waitScenarioAction_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the WaitScenarioAction

            test list:
                1. the wait is between the two orders
    """

    def test_functional_order(self):
        steps = []
        scenario = Scenario(scenarioActions=[ScenarioTool.create_wait_action(0.05), ScenarioTool.create_wait_action(0.01)], readOnly=False)
        scenario.on_action_ended = lambda action, failures: steps.append(action.waitScenarioActionDuration)
        assert scenario.run() == True
        assert steps == [0.05, 0.01]