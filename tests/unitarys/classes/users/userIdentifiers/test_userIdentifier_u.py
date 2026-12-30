"""extra import"""
import unittest

"""core imports"""
from classes.users.userIdentifiers.userIdentifier import *
from tests.commons.commonClassTests_u import *

class Test_userIdentifier_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserIdentifier

            heritage:
                CommonClassTests_u

            test list:
                nobody is accepted
                bad creation
    """

    coreClass = UserIdentifier

    def setUp(self):
        self.instance = UserIdentifier(readOnly=False)

    def test_nobody_is_accepted(self):
        assert self.instance.is_available() == self.instance.login("a", "b") == self.instance.check_session("a") == self.instance.logout("a") == self.instance.change_password("a", "b", "c") == False
        assert self.instance.get_waiting_time("a") == 0

    def test_bad_creation(self):
        with self.assertRaises(TypeError):
            UserIdentifier(id="bad")
