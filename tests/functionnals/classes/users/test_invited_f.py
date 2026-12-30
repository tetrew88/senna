"""extra import"""
import unittest

"""core imports"""
from classes.users.invited import *
from tests.commons.testHelpers.testUsers import *

class Test_invited_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the Invited

            heritage:
                UsersTests

            test list:
                saved account
    """

    def test_scenario_saved_account(self):
        storage = self.create_storage()
        user = Invited(userName="tetrew", readOnly=False)
        assert user.set_password(PASSWORD) == True
        assert storage.save_user(user) == True
        savedUser = self.create_storage().read_users()[0]
        assert (type(savedUser), savedUser.check_password(PASSWORD)) == (Invited, True)
