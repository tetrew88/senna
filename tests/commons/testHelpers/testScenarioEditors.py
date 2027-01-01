"""
    tools shared by the tests of the element which changes the actions of a scenario
"""

"""core imports"""
from globalValues import *
from classes.scenarios.scenario import Scenario
from classes.scenarios.scenarioActions.launchScenarioAction import LaunchScenarioAction
from classes.scenarios.scenarioActions.notificationScenarioAction import NotificationScenarioAction
from classes.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.scenarios.scenarioActions.waitScenarioAction import WaitScenarioAction
from classes.scenarios.scenarioManager import ScenarioManager
from classes.storages.elementStorage import ElementStorage

def create_actions(*names):
    """
        method used for create a wait by name
    """
    return [WaitScenarioAction(scenarioActionName=name, waitScenarioActionDuration=1, readOnly=False) for name in names]

def create_scenario(*names):
    return Scenario(scenarioName="Evening", scenarioActions=create_actions(*names), readOnly=False)

def create_scenario_manager(*scenarios):
    """
        method used for create a manager which keeps the scenarios in the memory of the test
    """
    manager = ScenarioManager(managerName="scenarios", readOnly=False)
    assert manager.open(ElementStorage(readOnly=False)) == True

    for scenario in scenarios:
        assert manager.add_scenario(scenario) == True

    return manager
