"""extra import"""
import unittest

"""core imports"""
from globalValues import NOTIFICATION_MANAGER
from classes.mainClass import MainClass
from tests.commons.testHelpers.testScenarios import *

class Test_notificationScenarioAction_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the NotificationScenarioAction

            heritage:
                ScenariosTests

            test list:
                the text is never in the events of the scenarios or in their log
                a bad manager does not stop the scenario
    """

    def test_security_text(self):
        manager = self.create_scenario_manager()
        action = ScenarioTool.create_notification_action("door", "the code is 4812")
        scenario = self.create_scenario(actions=[action])
        assert manager.add_scenario(scenario) == manager.update_action(scenario.uuid, action.uuid, {"notificationScenarioActionText": "the code is 4813"}) == manager.run_scenario(scenario.uuid) == manager.wait_scenario(scenario.uuid, 30) == True
        assert (scenario.scenarioState, self.scenariosEvents != []) == ("failed", True)

        for text in [str(event) for event in self.scenariosEvents] + [open(manager.logFilePath, encoding="utf-8").read()]:
            assert "the code is" not in text

    def test_security_bad_manager(self):
        scenario = self.create_scenario(actions=[ScenarioTool.create_notification_action("door"), ScenarioTool.create_wait_action(0.01)])
        assert scenario.run({NOTIFICATION_MANAGER: MainClass()}) == False
        assert (len(scenario.scenarioLastFailures), scenario.scenarioState) == (1, "failed")
