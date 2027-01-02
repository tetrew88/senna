"""extra import"""
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedCheckUsers import FailedCheckUsers
from classes.events.errors.userErrors.userOperationErrors.failedLoginUser import FailedLoginUser
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStarted import UserMonitorStarted
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStopped import UserMonitorStopped
from classes.monitors.userMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_userMonitor_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserMonitor

            heritage:
                UsersTests
                CommonClassTests_u

            attributes:
                manager: manager of the watched accounts: tetrew (administrator) and lea (guest)
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by the on_event of the monitor

            test list (in addition to the inherited tests):
                class conformity
                creation
                properties
                set_user_manager
                monitor without manager
                first check
                login and logout
                several sessions of a user
                expired session
                disabled account
                new and removed accounts
                changed category and password
                stronger fingerprint
                accounts not available
                repeated wrong passwords
                pause of an address
                error during a check
                get_event_classes
                start and stop
                event text and log level
                to_dict and from_dict
                __str__
                changed rights
                locked session
    """

    coreClass = UserMonitor

    def setUp(self):
        UsersTests.setUp(self)
        self.manager = self.create_manager()
        self.monitor = UserMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        assert self.monitor.set_user_manager(self.manager) == True
        self.events = []
        self.monitor.on_event = self.events.append

    def check(self):
        """
            method used for do a check and get its new events

                return:
                    list of tuple (class of the event, name of the user)
        """
        self.events.clear()
        self.monitor.check()

        return [(type(event), event.targetUserName) for event in self.events]

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor) == True

    def test_creation(self):
        monitor = UserMonitor()
        assert monitor.userManager is None
        assert (monitor.monitorInterval, monitor.monitorUserCount, monitor.monitorConnectedUserCount) == (MONITOR_INTERVAL, 0, 0)

        with self.assertRaises(TypeError):
            UserMonitor(monitorName=1)

    def test_properties(self):
        assert self.monitor.userManager is self.manager

        for name in ["userManager", "monitorUserCount", "monitorConnectedUserCount"]:
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, 1)

    def test_set_user_manager(self):
        self.check()
        assert self.monitor.monitorUserCount == 2
        assert self.monitor.set_user_manager(None) == False
        assert self.monitor.monitorUserCount == 2

        # the accounts of the previous manager are forgotten
        assert self.monitor.set_user_manager(UserManager()) == True
        assert self.monitor.monitorUserCount == 0
        assert UserMonitor().set_user_manager(self.manager) == False

    def test_monitor_without_manager(self):
        monitor = UserMonitor(readOnly=False)
        assert monitor.check() == False
        assert monitor.get_connected_users() == []

    def test_first_check(self):
        self.manager.login("tetrew", PASSWORD)
        assert self.check() == []
        assert self.monitor.check() == True
        assert (self.monitor.monitorUserCount, self.monitor.monitorConnectedUserCount, self.monitor.get_connected_users()) == (2, 1, ["tetrew"])

    def test_login_and_logout(self):
        self.check()
        session = self.manager.login("lea", OTHER_PASSWORD)
        assert self.check() == [(UserLoggedIn, "lea")]
        assert (self.events[0].targetUserCategory, self.monitor.get_connected_users()) == ("Invited", ["lea"])
        assert self.check() == []
        assert self.manager.logout(session.userSessionToken) == True
        assert self.check() == [(UserLoggedOut, "lea")]
        assert self.monitor.get_connected_users() == []

    def test_several_sessions_of_a_user(self):
        self.check()
        session = self.manager.login("tetrew", PASSWORD)
        self.manager.login("tetrew", PASSWORD, "media")
        self.manager.login("lea", OTHER_PASSWORD)
        assert sorted(name for eventClass, name in self.check()) == ["lea", "tetrew", "tetrew"]
        assert self.monitor.get_connected_users() == ["lea", "tetrew"]
        self.manager.logout(session.userSessionToken)
        assert self.check() == [(UserLoggedOut, "tetrew")]
        assert self.monitor.monitorConnectedUserCount == 2

    def test_expired_session(self):
        with freeze_time("2026-01-01 08:00:00") as clock:
            self.check()
            self.manager.login("lea", OTHER_PASSWORD)
            assert self.check() == [(UserLoggedIn, "lea")]
            clock.tick(12 * 3600 + 1)
            assert self.check() == [(UserSessionExpired, "lea")]

            # the old session stays in the storage until the next login
            assert self.check() == []

    def test_disabled_account(self):
        self.manager.login("lea", OTHER_PASSWORD)
        self.check()
        self.manager.set_user_active("lea", False)
        assert self.check() == [(UserDisabled, "lea"), (UserLoggedOut, "lea")]
        self.manager.set_user_active("lea", True)
        assert self.check() == [(UserActivated, "lea")]

    def test_new_and_removed_accounts(self):
        self.check()
        self.manager.create_user("paul", PASSWORD)
        self.manager.login("paul", PASSWORD)
        assert self.check() == [(UserRegistered, "paul"), (UserLoggedIn, "paul")]
        self.manager.remove_user("paul")
        assert self.check() == [(UserUnregistered, "paul"), (UserLoggedOut, "paul")]
        assert self.monitor.monitorUserCount == 2

    def test_changed_category_and_password(self):
        self.check()
        self.manager.set_user_category("lea", "SuperUser")
        assert self.check() == [(UserCategoryChanged, "lea")]
        assert self.events[0].targetUserCategory == "SuperUser"
        self.manager.reset_password("lea", PASSWORD)
        assert self.check() == [(UserPasswordChanged, "lea")]

    def test_stronger_fingerprint(self):
        # fingerprint of an old version of senna, with the same password
        user = self.manager.find_user("lea")
        user.userPasswordHash = "scrypt$3$8$1$" + "ab" * 16 + "$" + PasswordTool.compute_password_hash(OTHER_PASSWORD, b"\xab" * 16, 3, 8, 1).hex()
        assert self.manager._userStorage.save_user(user) == True
        self.check()
        assert self.manager.login("lea", OTHER_PASSWORD) != False
        assert self.manager.find_user("lea").userPasswordHash != user.userPasswordHash
        assert self.check() == [(UserLoggedIn, "lea")]

    def test_accounts_not_available(self):
        self.check()

        for name in ["read_users", "read_sessions"]:
            with mock.patch.object(self.manager, name, return_value=None):
                self.events.clear()
                assert self.monitor.check() == self.monitor.check() == False

                # signaled only one time, and nobody is signaled as removed
                assert [(type(event), event.subEvent) for event in self.events] == [(FailedCheckUsers, "accounts not available")]
                assert self.monitor.monitorUserCount == 2

            assert self.check() == []

        # manager which was never opened
        assert self.monitor.set_user_manager(UserManager()) == True
        assert self.monitor.check() == False

    def test_repeated_wrong_passwords(self):
        self.check()

        for index in range(4):
            self.manager.login("lea", "wrong password")
        assert self.check() == []
        assert self.monitor.check() == True
        self.manager.login("lea", "wrong password")
        assert self.check() == [(UserLoginPaused, "lea")]
        assert self.events[0].subEvent == "5 errors"

        # the same pause is not signaled again, but all is not good
        self.events.clear()
        assert self.monitor.check() == False
        assert self.events == []

        # a new error after the pause makes a longer one
        counter = ("both", "lea", "")
        self.manager._loginErrors[counter]["pauseEnd"] = 0
        assert self.monitor.check() == True
        self.manager.login("lea", "wrong password")
        assert self.check() == [(UserLoginPaused, "lea")]
        assert self.events[0].subEvent == "6 errors"

    def test_pause_of_an_address(self):
        self.check()

        # a name which does not exist: the name is not given, it could be a password
        for index in range(20):
            self.manager.login(f"unknown{index}", "wrong password", "media")
        assert self.check() == [(UserLoginPaused, "")]
        assert self.events[0].subEvent == "20 errors"

    def test_error_during_a_check(self):
        with mock.patch.object(self.manager, "get_login_pauses", side_effect=ValueError("motdepasse")):
            assert self.monitor.check() == False
        assert [(type(event), event.subEvent) for event in self.events] == [(FailedCheckUsers, "ValueError")]

    def test_get_event_classes(self):
        assert list(self.monitor.get_event_classes()) == list(Monitor.get_event_classes(self.monitor))

        for name, eventClass in self.monitor.get_event_classes().items():
            assert issubclass(eventClass, Monitor.get_event_classes(self.monitor)[name]), name

    def test_start_and_stop(self):
        assert self.monitor.start() == True
        assert self.monitor.stop() == True
        assert [type(event) for event in self.events] == [UserMonitorStarted, UserMonitorStopped]
        assert self.events[0].targetMonitorName == "testMonitor"

    def test_event_text_and_log_level(self):
        for event, text, level in [
            (UserLoggedIn(targetUserName="lea"), "user logged in: lea", "INFO"),
            (UserSessionExpired(targetUserName="lea"), "user session expired: lea", "INFO"),
            (UserLoginPaused(targetUserName="lea", subEvent="5 errors"), "user login paused: lea (5 errors)", "ERROR"),
            (UserLoginPaused(subEvent="20 errors"), "user login paused: 20 errors", "ERROR"),
            (FailedLoginUser(targetUserName="lea"), "failed login user: lea", "ERROR"),
            (FailedCheckUsers(subEvent="ValueError"), "failed check users: ValueError", "ERROR"),
        ]:
            assert self.monitor.get_event_text(event) == text
            assert self.monitor.get_event_log_level(event) == level

    def test_to_dict_and_from_dict(self):
        self.check()
        data = self.monitor.to_dict()
        assert data["monitorName"] == "testMonitor"
        loaded = UserMonitor.__init_from_dict__(data)
        assert loaded.monitorName == "testMonitor"
        assert (loaded.userManager, loaded.monitorUserCount) == (None, 0)

    def test__str__(self):
        self.check()
        assert "monitorUserCount: 2" in str(self.monitor)
        assert "monitorConnectedUserCount: 0" in str(self.monitor)
        self.monitor._monitorName = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT

    def test_changed_rights(self):
        self.check()
        assert self.manager.set_user_right("lea", "openDoors", "allowed") == self.manager.set_user_right("lea", "controlLights", "refused") == True
        self.check()
        assert [(type(event), event.targetUserName, event.changedUserRightName, event.changedUserRightState) for event in self.events] == [(UserRightsChanged, "lea", "controlLights", "refused"), (UserRightsChanged, "lea", "openDoors", "allowed")]
        assert self.check() == []
        assert self.manager.reset_user_rights("lea") == True
        self.check()
        assert [event.changedUserRightState for event in self.events] == ["default", "default"]

    def test_locked_session(self):
        session = self.manager.login("lea", OTHER_PASSWORD)
        self.check()
        self.manager.lock_session(session.userSessionToken)
        assert self.check() == [(UserSessionLocked, "lea")]
        assert self.check() == []
        self.manager.unlock_session(session.userSessionToken, OTHER_PASSWORD)
        assert self.check() == [(UserSessionUnlocked, "lea")]
