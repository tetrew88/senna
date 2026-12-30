"""extra import"""
import unittest

"""core imports"""
from classes.users.superUser import *
from tests.commons.testHelpers.testUsers import *

class Test_superUser_s(UsersTests, unittest.TestCase):
    """
        security testing class of the SuperUser

            heritage:
                UsersTests

            test list:
                rights come from the class
    """

    def test_security_rights_come_from_the_class(self):
        user = SuperUser(userName="tetrew", readOnly=False)

        with self.assertRaises(PermissionError):
            user.userCategories = ["Admin"]
        assert user.update({"userCategory": "Admin", "userCategories": ["Admin"]}) == False
        assert user.has_category("Admin") == False
