"""extra import"""
from unittest import mock

from freezegun import freeze_time
import unittest

"""core imports"""
from classes.users.userIdentifiers.userManager import *
from tests.commons.testHelpers.testUsers import *

class Test_userManager_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the UserManager

            heritage:
                UsersTests

            test list:
                life of an account
                expired session
                pause
                rights after a restart
    """

    def test_scenario_life_of_an_account(self):
        manager = self.create_manager()
        token = manager.login("lea", OTHER_PASSWORD).userSessionToken
        assert manager.check_session(token).has_category("SuperUser") == False

        # the session receives the new rights without a new login
        assert manager.set_user_category("lea", "SuperUser") == True
        assert manager.check_session(token).has_category("SuperUser") == True

        # another program reads the same accounts
        other = UserManager(readOnly=False)
        assert other.open(self.create_storage()) == True
        assert other.check_session(token).userName == "lea"
        assert other.remove_user("lea") == True
        assert manager.check_session(token) == False

    def test_scenario_expired_session(self):
        manager = self.create_manager()

        with freeze_time("2026-12-29 10:00:00", ignore=["threading"]):
            token = manager.login("lea", OTHER_PASSWORD).userSessionToken
        with freeze_time("2026-12-29 21:59:00"):
            assert manager.check_session(token) != False
        with freeze_time("2026-12-29 22:01:00"):
            assert manager.check_session(token) == False

    def test_scenario_pause(self):
        manager = self.create_manager()
        now = time.monotonic()

        with mock.patch("classes.users.userIdentifiers.userManager.time.monotonic", side_effect=lambda: now):
            for index in range(4):
                assert manager.login("lea", PASSWORD) == False
            # a good password forgets the errors
            assert manager.login("lea", OTHER_PASSWORD) != False

            for index in range(5):
                assert manager.get_waiting_time("lea") == 0
                assert manager.login("lea", PASSWORD) == False
            assert manager.get_waiting_time("LEA") == 60
            assert manager.login("lea", OTHER_PASSWORD) == False
            assert type(self.receivedEvents[-1]).__name__ == "UserLoginPaused"
            assert (manager.get_waiting_time("tetrew"), manager.get_waiting_time("lea", "phone")) == (0, 0)

            # the pause becomes longer
            now += 61
            assert manager.login("lea", PASSWORD) == False
            assert manager.get_waiting_time("lea") == 120
            now += 121
            assert manager.login("lea", OTHER_PASSWORD) != False

            # the errors are forgotten
            for index in range(4):
                manager.login("lea", PASSWORD)
            now += 100000
            manager.login("lea", PASSWORD)
            assert manager.get_waiting_time("lea") == 0

    def test_scenario_rights_after_a_restart(self):
        manager = self.create_manager()
        assert manager.set_user_right("lea", "openDoors", "allowed") == True
        assert manager.set_user_category("lea", "SuperUser") == manager.set_user_right("lea", "controlAlarm", "refused") == True

        other = UserManager(readOnly=False)
        assert other.open(self.create_storage()) == True
        user = other.get_user("lea")
        assert (user.userCategory, user.userAllowedRights, user.userRefusedRights) == ("SuperUser", ["openDoors"], ["controlAlarm"])
        assert [other.get_user_rights(user)[name] for name in ["openDoors", "controlAlarm", "controlLights"]] == [True, False, True]
