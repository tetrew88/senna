"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testPersons import *

class Test_personAuthorizationManager_s(PersonsTests, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationManager

            heritage:
                PersonsTests

            test list:
                a file which can not be read gives no access
                only True gives an access
    """

    def test_security_damaged_file(self):
        accesses = self.manager.get_access_manager()
        assert accesses.set_access("application", "films", "age", True) == True
        path = accesses._elementStorage.storagePath

        with open(path, "wb") as file:
            file.write(b"damaged")

        assert self.create_person_manager().get_access_manager().is_allowed("application", "films", "age") == False

    def test_security_only_true(self):
        accesses = self.manager.get_access_manager()

        for value in [1, "True", None]:
            accesses.set_access("application", "films", "age", value)
            assert accesses.is_allowed("application", "films", "age") == False
