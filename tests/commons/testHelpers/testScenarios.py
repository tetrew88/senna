"""
    tools shared by the tests of the scenarios: devices, manager of scenarios, actions which wait, fail or crash
"""

"""extra import"""
import os
import threading

"""core imports"""
from globalValues import BUTTON_LONG_PRESS
from globalValues import BUTTON_SHORT_PRESS
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from globalValues import SCENARIO_TARGET_DEVICE
from classes.scenarios.scenarioManager import ScenarioManager
from classes.scenarios.scenario import Scenario
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.remoteController import RemoteController
from classes.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.scenarios.scenarioConditions.scenarioCondition import ScenarioCondition
from classes.scenarios.scenarioTriggers.scenarioTrigger import ScenarioTrigger
from classes.events.event import Event
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceButtonPressed import HomeAutomationDeviceButtonPressed
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueChanged import HomeAutomationDeviceValueChanged
from classes.storages.elementStorage import ElementStorage
from classes.tools.homeAutomationTools.deviceScenarioTool import DeviceScenarioTool
from classes.tools.scenarioTools.scenarioTool import ScenarioTool
from tests.commons.testHelpers.testDevices import *

class BlockedAction(ScenarioAction):
    """
        action of a mod which waits for the end of the test, it does not listen to the stop of its scenario
    """
    # isStarted: the action is in progress, endRequest: end of the action, asked by the test
    isStarted = threading.Event()
    endRequest = threading.Event()

    def execute(self, scenario, programManagers):
        BlockedAction.isStarted.set()
        BlockedAction.endRequest.wait(30)

        return []


class CrashedAction(ScenarioAction):
    """
        action of a mod which crashes, the text of its error is private
    """
    def execute(self, scenario, programManagers):
        raise ZeroDivisionError(RELAY_CODE)


class EventTrigger(ScenarioTrigger):
    """
        trigger of a mod which accepts all the events
    """
    def is_triggered(self, event, programManagers):
        return True


class CrashedTrigger(ScenarioTrigger):
    """
        trigger of a mod which crashes, the text of its error is private
    """
    def is_triggered(self, event, programManagers):
        raise ZeroDivisionError(RELAY_CODE)


class CrashedCondition(ScenarioCondition):
    """
        condition of a mod which crashes, the text of its error is private
    """
    def is_fulfilled(self, scenario, programManagers):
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
        self.programManagers = {HOME_AUTOMATION_DEVICE_MANAGER: self.deviceManager}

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
        assert manager.add_program_manager(HOME_AUTOMATION_DEVICE_MANAGER, self.deviceManager) == manager.open(storage) == True
        self.scenariosEvents.clear()

        return manager

    def create_scenario(self, name: str = "good night", actions: list = None):
        """
            method used for create a scenario (actions: None for turn down the lamp)
        """
        if actions is None:
            actions = [DeviceScenarioTool.create_device_action("brightness", 20, SCENARIO_TARGET_DEVICE, self.lamp.uuid, actionName="lamp")]

        return Scenario(scenarioName=name, scenarioActions=actions, readOnly=False)

    def get_answers(self, trigger: ScenarioTrigger, device, key: str, contents: list):
        """
            method used for give contents to a value of a device, one after the other: for each one, True if the trigger accepts one of the events of the manager of devices
        """
        answers = []

        for content in contents:
            self.receivedEvents.clear()
            assert self.deviceManager.confirm_value(device.uuid, key, content) == True
            answers.append(any(trigger.is_triggered(event, self.programManagers) for event in self.receivedEvents))

        return answers

    def get_scenarios_events_names(self):
        """
            method used for get the names of the classes of the events of the manager of scenarios, then forget them
        """
        names = [type(event).__name__ for event in self.scenariosEvents]
        self.scenariosEvents.clear()

        return names
