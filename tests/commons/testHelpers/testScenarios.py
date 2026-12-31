"""
    tools shared by the tests of the scenarios: devices, manager of scenarios, actions which wait, fail or crash
"""

"""extra import"""
import os
import threading

"""core imports"""
from globalValues import SCENARIO_TARGET_DEVICE
from classes.homeAutomation.homeAutomationManagers.scenarioManager import ScenarioManager
from classes.homeAutomation.scenarios.scenario import Scenario
from classes.homeAutomation.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.storages.elementStorage import ElementStorage
from classes.tools.homeAutomationTools.scenarioTool import ScenarioTool
from tests.commons.testHelpers.testDevices import *

class BlockedAction(ScenarioAction):
    """
        action of a mod which waits for the end of the test, it does not listen to the stop of its scenario
    """
    # isStarted: the action is in progress, endRequest: end of the action, asked by the test
    isStarted = threading.Event()
    endRequest = threading.Event()

    def execute(self, scenario, deviceManager):
        BlockedAction.isStarted.set()
        BlockedAction.endRequest.wait(30)

        return []


class CrashedAction(ScenarioAction):
    """
        action of a mod which crashes, the text of its error is private
    """
    def execute(self, scenario, deviceManager):
        raise ZeroDivisionError(RELAY_CODE)


class ScenariosTests(DevicesTests):
    """
        mother of the tests which use a manager of scenarios, with the lamp and the relay of DevicesTests
    """
    def setUp(self):
        DevicesTests.setUp(self)
        BlockedAction.isStarted.clear()
        BlockedAction.endRequest.clear()
        self.addCleanup(BlockedAction.endRequest.set)
        self.scenariosEvents = []
        self.deviceManager = self.create_domicile()

    def create_scenarios_storage(self):
        """
            method used for create a storage of scenarios in an encrypted file of the temporary folder
        """
        storage = EncryptedElementStorage(storageName="scenarios", storagePath=os.path.join(self.directory, "scenarios", "scenarios.sen"), readOnly=False)
        assert storage.open() == True

        return storage

    def create_scenario_manager(self, storage: ElementStorage = None, managerClass: type = ScenarioManager):
        """
            method used for create a manager without scenario, it keeps its events in scenariosEvents (storage: None for the memory of the program)
        """
        if storage is None:
            storage = ElementStorage(readOnly=False)

        manager = managerClass(managerName="scenarios", logFilePath=os.path.join(self.directory, "logs", "scenarios.log"), readOnly=False)
        manager.on_event = self.scenariosEvents.append
        assert manager.set_device_manager(self.deviceManager) == manager.open(storage) == True
        self.scenariosEvents.clear()

        return manager

    def create_scenario(self, name: str = "good night", actions: list = None):
        """
            method used for create a scenario (actions: None for turn down the lamp)
        """
        if actions is None:
            actions = [ScenarioTool.create_device_action("brightness", 20, SCENARIO_TARGET_DEVICE, self.lamp.uuid, actionName="lamp")]

        return Scenario(scenarioName=name, scenarioActions=actions, readOnly=False)

    def get_scenarios_events_names(self):
        """
            method used for get the names of the classes of the events of the manager of scenarios, then forget them
        """
        names = [type(event).__name__ for event in self.scenariosEvents]
        self.scenariosEvents.clear()

        return names
