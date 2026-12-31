"""extra import"""
import unittest

"""core imports"""
from classes.storages.elementManager import *
from classes.events.elementManagerEvents.elementManagerOperationEvents.elementManagerOpened import ElementManagerOpened
from tests.commons.testHelpers.testStorages import *


class Test_elementManager_f(StoragesTests, unittest.TestCase):
    """
        functional testing class of the ElementManager

            heritage:
                StoragesTests

            test list:
                a mod writes its own manager
    """

    def test_scenario_manager_of_a_mod(self):
        events = []

        class GardenManager(ElementManager):
            """
                example of mod: a manager which keeps plants
            """
            def on_event(self, event):
                events.append(event)

            def add_plant(self, name: str):
                return self._elementStorage.save_element({"uuid": name, "name": name})

        manager = GardenManager(managerName="garden", logFilePath=os.path.join(self.directory, "garden.log"), readOnly=False)
        assert manager.open(self.create_storage()) == True
        assert isinstance(events[0], ElementManagerOpened) == True
        assert manager.add_plant("rose") == True
        assert self.create_storage().read_element("rose") == {"uuid": "rose", "name": "rose"}
        assert "element manager opened" in LogFileTool.read_file(manager.logFilePath)