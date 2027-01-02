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
                rights
                lock
                pin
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

    def test_rights(self):
        manager = UserRightManager(readOnly=False)
        assert self.instance.get_right_manager() is self.instance.get_right_manager()
        assert self.instance.set_right_manager("bad") == UserIdentifier().set_right_manager(manager) == False
        assert self.instance.set_right_manager(manager) == True
        assert self.instance.get_right_manager() is manager
        assert self.instance.is_allowed("token", "controlLights") == self.instance.check_right("token", "controlLights") == False

    def test_lock(self):
        assert self.instance.lock_session("a") == self.instance.unlock_session("a", "b") == False

    def test_pin(self):
        assert self.instance.unlock_session_with_pin("a", "1234") == self.instance.can_use_pin("a") == self.instance.change_pin("a", "b", "1234") == self.instance.remove_pin("a") == False
