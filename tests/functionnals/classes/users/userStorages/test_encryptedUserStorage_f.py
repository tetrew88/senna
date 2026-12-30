"""extra import"""
import threading
import unittest

"""core imports"""
from classes.users.userStorages.encryptedUserStorage import *
from tests.commons.testHelpers.testUsers import *

class Test_encryptedUserStorage_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the EncryptedUserStorage

            heritage:
                UsersTests

            test list:
                several programs
    """

    def test_scenario_several_programs(self):
        self.create_storage()

        def save_users(number):
            storage = self.create_storage()
            assert all(storage.save_user(User(userName=f"user {number} {index}")) for index in range(5))
            results.append(number)

        results = []
        threads = [threading.Thread(target=save_users, args=(number,)) for number in range(4)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        # no change is lost
        assert len(results) == 4
        assert len(self.create_storage().read_users()) == 20
