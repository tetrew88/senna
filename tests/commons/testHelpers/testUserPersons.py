"""
    tools shared by the tests of the accounts linked to persons
"""

"""core imports"""
from globalValues import USER_RIGHT_OPEN_DOORS
from tests.commons.testHelpers.testUsers import *

class UserPersonsTests(UsersTests):
    """
        mother of the tests which use accounts linked to persons: lea is a child of the house (born in 2019), tetrew has no person
    """
    def setUp(self):
        UsersTests.setUp(self)
        self.receivedEvents = []
        self.manager = self.create_computer_manager()
        assert self.manager.create_first_administrator("tetrew", PASSWORD) == self.manager.create_user("lea", OTHER_PASSWORD, "SuperUser") == True
        self.persons = self.manager.get_person_manager()
        self.lea = self.persons.create_person("Léa", personBirthDate="2019-03-08")
        assert self.manager.set_user_person("lea", self.lea.uuid) == True
        self.token = self.manager.login("lea", OTHER_PASSWORD).userSessionToken
        self.receivedEvents.clear()

    def create_computer_manager(self):
        """
            method used for create a manager which keeps its events in receivedEvents: called twice, two programs use the same accounts
        """
        manager = UserManager.create_computer_manager(os.path.join(self.directory, "computer"))

        for eventManager in [manager, manager.get_right_manager()]:
            eventManager.on_event = self.receivedEvents.append

        return manager
