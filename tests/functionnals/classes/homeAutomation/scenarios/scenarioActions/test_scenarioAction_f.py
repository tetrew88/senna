"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_scenarioAction_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the ScenarioAction

            test list:
                1. a mod writes a new action, the scenario does it
    """

    def test_functional_action_of_a_mod(self):
        said = []

        class SayScenarioAction(ScenarioAction):
            def execute(self, scenario, deviceManager):
                said.append(self.extraData["text"])
                return []

        scenario = Scenario(scenarioActions=[SayScenarioAction(extraData={"text": "good night"})], readOnly=False)
        assert ScenarioTool.build_scenario(ScenarioTool.get_scenario_record(scenario)).run() == True
        assert said == ["good night"]