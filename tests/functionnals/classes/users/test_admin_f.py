"""extra import"""
import unittest

"""core imports"""
from classes.users.admin import *
from tests.commons.testHelpers.testUsers import *

class Test_admin_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the Admin

            heritage:
                UsersTests

            test list:
                saved account
    """

    def test_scenario_saved_account(self):
        storage = self.create_storage()
        user = Admin(userName="tetrew", readOnly=False)
        assert user.set_password(PASSWORD) == True
        assert storage.save_user(user) == True
        savedUser = self.create_storage().read_users()[0]
        assert (type(savedUser), savedUser.check_password(PASSWORD)) == (Admin, True)
