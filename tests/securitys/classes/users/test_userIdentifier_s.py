"""extra import"""
import unittest

"""core imports"""
from classes.users.userClient import UserClient
from classes.users.userIdentifier import *
from classes.users.userManager import UserManager

class Test_userIdentifier_s(unittest.TestCase):
    """
        security testing class of the UserIdentifier

            test list:
                closed by default
    """

    def test_security_closed_by_default(self):
        for identifier in [UserIdentifier(), UserManager(), UserClient()]:
            assert identifier.is_available() == identifier.login("tetrew", "motdepasse") == identifier.check_session("token") == False
