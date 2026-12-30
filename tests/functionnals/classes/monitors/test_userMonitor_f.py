"""extra import"""
import os
import time
import unittest

"""core imports"""
from classes.monitors.userMonitor import *
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from tests.commons.testHelpers.testUsers import *

class Test_userMonitor_f(UsersTests, unittest.TestCase):
    """
        functional testing class of the UserMonitor

            heritage:
                UsersTests

            test scenarios:
                1. In the background: a guest comes, somebody tries its password, the administrator disables the account
                2. The home page and the browser are two programs: the monitor of the first one sees the logins of the second one
    """

    def wait_until(self, condition, timeout: float = 30):
        """
            method used for wait until a condition is true
        """
        startTime = time.monotonic()

        while condition() == False and time.monotonic() - startTime < timeout:
            time.sleep(0.02)

        return condition()

    def test_scenario_day_of_a_guest(self):
        manager = self.create_manager()
        names = []

        class HomeMonitor(UserMonitor):
            """
                example of program: it only writes what happens
            """
            def on_event(self, event):
                names.append(type(event).__name__)

        monitor = HomeMonitor(monitorName="users", monitorInterval=0.05, logFilePath=os.path.join(self.directory, "logs", "monitor.log"), readOnly=False)
        assert monitor.set_user_manager(manager) == True
        self.addCleanup(monitor.stop)
        assert monitor.start() == True
        assert self.wait_until(lambda: monitor.monitorUserCount == 2) == True

        assert manager.login("lea", OTHER_PASSWORD, "phone") != False
        assert self.wait_until(lambda: monitor.get_connected_users() == ["lea"]) == True

        for index in range(5):
            assert manager.login("lea", "wrong password", "media") == False
        assert self.wait_until(lambda: "UserLoginPaused" in names) == True

        # the monitor never acts alone: the account still works from the other address
        assert manager.login("lea", OTHER_PASSWORD, "phone") != False
        assert manager.set_user_active("lea", False) == True
        assert self.wait_until(lambda: monitor.get_connected_users() == [] and "UserDisabled" in names) == True
        assert monitor.stop() == True

        text = LogFileTool.read_file(monitor.logFilePath)
        for line in ["user logged in: lea", "user login paused: lea (5 errors)", "user disabled: lea", "user logged out: lea"]:
            assert line in text, line

    def test_scenario_two_programs(self):
        home = self.create_manager()
        browser = UserManager(readOnly=False)
        assert browser.open(self.create_storage()) == True

        monitor = UserMonitor(readOnly=False)
        assert monitor.set_user_manager(home) == True
        assert monitor.check() == True

        session = browser.login("tetrew", PASSWORD, "phone")
        assert monitor.check() == True
        assert monitor.get_connected_users() == ["tetrew"]
        assert browser.logout(session.userSessionToken) == True
        assert monitor.check() == True
        assert monitor.get_connected_users() == []
