"""extra import"""
import unittest

"""core imports"""
from classes.persons.personPreference import PersonPreference
from tests.commons.testHelpers.testUserPersons import *

class Test_userPersons_s(UserPersonsTests, unittest.TestCase):
    """
        security testing class of the accounts linked to persons: User, UserSession, UserManager, UserRight, UserRightManager, UserClient, UserServer, UserMonitor

            heritage:
                UserPersonsTests

            test list:
                the birth date and the picture never leave the computer, even if they are allowed
                a program of another computer can not take the access of an application
                a damaged file of the ages keeps the last ages known, a damaged file of the persons refuses the rights with an age
                the birth date is never in the session, in an event or in a log
    """

    def test_security_local_informations(self):
        server, client = self.start_network(self.manager)

        for name in ["birthDate", "picture"]:
            assert self.persons.get_access_manager().set_access("system", "media:films", name, True) == True
            assert client.get_person_information(self.token, name, "films") is None

    def test_security_stolen_access(self):
        server, client = self.start_network(self.manager)
        assert self.persons.get_access_manager().set_access("application", "films", "age", True) == True
        assert client.get_person_information(self.token, "age", "films", "application") is None
        # the kind and the owner written by the client are ignored
        assert client.add_person_preference(PersonPreference(personPreferenceName="a", personPreferenceOwner="application:films"), "x", "application") == True
        assert self.persons.get_preference_manager().get_preference("a").personPreferenceOwner == "system:media:x"

    def test_security_damaged_files(self):
        rights = self.manager.get_right_manager()
        assert rights.set_right_minimum_age(USER_RIGHT_OPEN_DOORS, 6) == self.manager.is_allowed(self.token, USER_RIGHT_OPEN_DOORS) == True
        self.damage(rights)
        assert rights.get_minimum_age(USER_RIGHT_OPEN_DOORS) == 6
        self.damage(self.persons)
        assert self.manager.is_allowed(self.token, USER_RIGHT_OPEN_DOORS) == False

    def damage(self, manager):
        """
            method used for damage the file of a manager
        """
        with open(manager._elementStorage.storagePath, "wb") as file:
            file.write(b"damaged")

    def test_security_birth_date(self):
        assert self.manager.set_user_person("lea", "") == self.manager.set_user_person("lea", self.lea.uuid) == True
        assert "2019-03-08" not in str(self.manager.check_session(self.token))
        assert "2019-03-08" not in str(self.manager.get_user("lea").to_dict())
        assert not any("2019-03-08" in str(event) for event in self.receivedEvents)

        directory = os.path.join(self.directory, "computer")
        for name in os.listdir(directory):
            with open(os.path.join(directory, name), "rb") as file:
                assert b"2019-03-08" not in file.read(), name
