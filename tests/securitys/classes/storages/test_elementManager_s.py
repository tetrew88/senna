"""extra import"""
import unittest

"""core imports"""
from classes.storages.elementManager import *
from tests.commons.testHelpers.testStorages import *


class Test_elementManager_s(StoragesTests, unittest.TestCase):
    """
        security testing class of the ElementManager

            heritage:
                StoragesTests

            test list:
                paths never written in the events and in the log
    """

    def test_security_paths_never_in_events(self):
        manager = ElementManager(managerName="home", logFilePath=os.path.join(self.directory, "home.log"), readOnly=False)
        manager.on_event = self.receivedEvents.append
        assert manager.open(self.create_storage(False)) == False
        assert manager.open(self.create_storage()) == True

        for text in [LogFileTool.read_file(manager.logFilePath), *[event.to_json() for event in self.receivedEvents], *[str(event) for event in self.receivedEvents]]:
            assert os.path.basename(self.directory) not in text
            assert "elements.sen" not in text