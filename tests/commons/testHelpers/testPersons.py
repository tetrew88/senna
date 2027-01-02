"""
    tools shared by the tests of the persons: managers which use the same files, as several programs of the same computer
"""

"""extra import"""
import os

"""core imports"""
from classes.persons.personManager import PersonManager
from tests.commons.testHelpers.testStorages import *

class PersonsTests(StoragesTests):
    """
        mother of the tests which use a manager of persons: nothing is written in the folder of the user
    """
    def setUp(self):
        StoragesTests.setUp(self)
        self.manager = self.create_person_manager()
        self.receivedEvents.clear()

    def create_person_manager(self):
        """
            method used for create a manager which keeps its events in receivedEvents, as its managers of preferences and of authorizations
        """
        manager = PersonManager.create_computer_manager(os.path.join(self.directory, "users"))
        assert manager.is_available() == True

        for eventManager in [manager, manager.get_preference_manager(), manager.get_access_manager()]:
            eventManager.on_event = self.receivedEvents.append

        return manager

    def break_storage(self, manager):
        """
            method used for simulate a disk which can not be written
        """
        manager._elementStorage.write_data = lambda data: False
