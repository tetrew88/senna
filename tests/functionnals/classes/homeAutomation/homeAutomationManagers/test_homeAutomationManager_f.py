"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.homeAutomationManager import *
from classes.events.homeAutomationManagerEvents.homeAutomationManagerOperationEvents.homeAutomationManagerOpened import HomeAutomationManagerOpened
from tests.commons.testHelpers.testStorages import *


class Test_homeAutomationManager_f(StoragesTests, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManager

            heritage:
                StoragesTests

            test list:
                a mod writes its own manager
    """

    def test_scenario_manager_of_a_mod(self):
        events = []

        class GardenManager(HomeAutomationManager):
            """
                example of mod: a manager which keeps plants
            """
            def on_event(self, event):
                events.append(event)

            def add_plant(self, name: str):
                return self._elementStorage.save_element({"uuid": name, "name": name})

        manager = GardenManager(managerName="garden", logFilePath=os.path.join(self.directory, "garden.log"), readOnly=False)
        assert manager.open(self.create_storage()) == True
        assert isinstance(events[0], HomeAutomationManagerOpened) == True
        assert manager.add_plant("rose") == True
        assert self.create_storage().read_element("rose") == {"uuid": "rose", "name": "rose"}
        assert "home automation manager opened" in LogFileTool.read_file(manager.logFilePath)