"""extra import"""
import unittest

"""core imports"""
from classes.persons.personPreference import PersonPreference
from tests.commons.testHelpers.testUserPersons import *

class Test_userPersons_f(UserPersonsTests, unittest.TestCase):
    """
        functional testing class of the accounts linked to persons: User, UserSession, UserManager, UserRight, UserRightManager, UserClient, UserServer, UserMonitor

            heritage:
                UserPersonsTests

            test scenarios:
                1. a program of another computer adds its preference, asks an access, and receives the age
                2. the minimum age chosen on a computer is applied on another one
                3. after a restart, the persons and the ages are found again
    """

    def test_scenario_program_of_another_computer(self):
        server, client = self.start_network(self.manager)
        assert client.add_person_preference(PersonPreference(personPreferenceName="media.room", personPreferenceText="Pièce"), "films") == True
        assert client.set_person_preference(self.token, "media.room", "Salon", "films") == True
        assert client.get_person_information(self.token, "media.room", "films") == "Salon"
        assert client.ask_person_access(["age"], "films") == True
        assert client.get_person_information(self.token, "age", "films") is None
        assert self.persons.get_access_manager().set_access("system", "media:films", "age", True) == True
        assert client.get_person_information(self.token, "age", "films") == client.check_session(self.token).userAge >= 7
        assert (client.is_old_enough(self.token, 6), client.is_old_enough(self.token, 99)) == (True, False)
        assert client.add_person_preference(None, "films") == False

    def test_scenario_minimum_age_by_the_network(self):
        server, client = self.start_network(self.manager)
        assert client.is_allowed(self.token, USER_RIGHT_OPEN_DOORS) == True
        assert self.manager.get_right_manager().set_right_minimum_age(USER_RIGHT_OPEN_DOORS, 12) == True
        assert client.is_allowed(self.token, USER_RIGHT_OPEN_DOORS) == False
        assert self.manager.set_user_right("lea", USER_RIGHT_OPEN_DOORS, "allowed") == True
        assert client.is_allowed(self.token, USER_RIGHT_OPEN_DOORS) == True

    def test_scenario_restart(self):
        assert self.manager.get_right_manager().set_right_minimum_age(USER_RIGHT_OPEN_DOORS, 12) == True
        manager = self.create_computer_manager()
        assert (manager.get_right_manager().get_minimum_age(USER_RIGHT_OPEN_DOORS), manager.get_user_person("lea").personName, manager.is_allowed(self.token, USER_RIGHT_OPEN_DOORS)) == (12, "Léa", False)
