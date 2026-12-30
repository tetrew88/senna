"""extra import"""
import unittest

"""core imports"""
from classes.users.userStorages.userStorage import *
from tests.commons.testHelpers.testUsers import *

class Test_userStorage_s(UsersTests, unittest.TestCase):
    """
        security testing class of the UserStorage

            heritage:
                UsersTests

            test list:
                damaged account
                category of another class
    """

    def test_security_damaged_account(self):
        storage = UserStorage()
        assert storage.save_user(User(userName="tetrew")) == storage.save_user(User(userName="lea")) == True

        # nobody can take the name of an account which can not be read
        for badValues in [{"userPasswordHash": "bad"}, {"userName": 1}, {"userName": ""}]:
            data = storage.read_data()["users"][0].copy()
            storage.read_data()["users"][0].update(badValues)
            assert storage.read_users() is None
            storage.read_data()["users"][0].update(data)

    def test_security_category_of_another_class(self):
        storage = UserStorage()
        assert storage.save_user(User(userName="tetrew")) == True

        for category in ["Message", "Unknown", None, 1]:
            storage.read_data()["users"][0]["userCategory"] = category
            assert storage.read_users()[0].userCategory == "Invited"
