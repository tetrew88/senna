"""extra import"""
import unittest

"""core imports"""
from classes.persons.personPreference import PersonPreference
from tests.commons.testHelpers.testPersons import *

class Test_personPreferenceManager_s(PersonsTests, unittest.TestCase):
    """
        security testing class of the PersonPreferenceManager

            heritage:
                PersonsTests

            test list:
                a program can not take the preference of another one, or an information of the persons
    """

    def test_security_stolen_preference(self):
        preferences = self.manager.get_preference_manager()
        assert preferences.add_preference(PersonPreference(personPreferenceName="meteo.city", personPreferenceOwner="application:meteo")) == True

        for name in ["meteo.city", "birthDate", "contacts", "foodAllergies"]:
            assert preferences.add_preference(PersonPreference(personPreferenceName=name, personPreferenceOwner="application:thief")) == False

        assert preferences.get_preference("meteo.city").personPreferenceOwner == "application:meteo"
