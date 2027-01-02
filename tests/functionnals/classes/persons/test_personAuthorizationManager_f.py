"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testPersons import *

class Test_personAuthorizationManager_f(PersonsTests, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationManager

            heritage:
                PersonsTests

            test scenarios:
                1. what a program writes is used by another one
    """

    def test_functional_two_programs(self):
        assert self.manager.get_access_manager().set_access("application", "films", "age", True) == True
        assert self.create_person_manager().get_access_manager().is_allowed("application", "films", "age") == True
