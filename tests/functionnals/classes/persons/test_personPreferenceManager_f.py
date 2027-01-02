"""extra import"""
import unittest

"""core imports"""
from classes.persons.personPreference import PersonPreference
from tests.commons.testHelpers.testPersons import *

class Test_personPreferenceManager_f(PersonsTests, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceManager

            heritage:
                PersonsTests

            test scenarios:
                1. what a program writes is used by another one
    """

    def test_functional_two_programs(self):
        assert self.manager.get_preference_manager().add_preference(PersonPreference(personPreferenceName="meteo.city", personPreferenceOwner="application:meteo")) == True
        assert self.create_person_manager().get_preference_manager().get_preference("meteo.city").personPreferenceOwner == "application:meteo"
