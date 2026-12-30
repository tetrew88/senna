"""extra import"""
import os
import threading
import unittest

"""core imports"""
from classes.events.errors.error import Error
from classes.monitors.userMonitor import *
from tests.commons.testHelpers.testUsers import *

class Test_userMonitor_s(UsersTests, unittest.TestCase):
    """
        security testing class of the UserMonitor

            heritage:
                UsersTests

            test scenarios:
                1. The monitor never changes an account or a session
                2. A password, a token, an address, a fingerprint or an unknown name are never in the log, the events or the monitor
                3. Damaged accounts are never signaled as removed
                4. Logins and logouts by several threads during the checks
    """

    def setUp(self):
        UsersTests.setUp(self)
        self.events = []
        self.manager = self.create_manager()
        self.monitor = UserMonitor(monitorInterval=0.01, logFilePath=os.path.join(self.directory, "monitor.log"), readOnly=False)
        self.monitor.on_event = self.events.append
        assert self.monitor.set_user_manager(self.manager) == True
        self.addCleanup(self.monitor.stop)

    def test_security_monitor_only_reads(self):
        session = self.manager.login("lea", OTHER_PASSWORD, "phone")

        for index in range(6):
            self.manager.login("lea", "wrong password", "media")

        data = self.manager._userStorage.read_data()
        for index in range(3):
            self.monitor.check()
        assert self.manager._userStorage.read_data() == data
        assert self.manager.check_session(session.userSessionToken) != False

    def test_security_private_informations(self):
        self.monitor.check()
        session = self.manager.login("lea", OTHER_PASSWORD, "192.168.1.66")

        # some people write their password in place of their name
        for index in range(20):
            self.manager.login("jeton-secret", "valeur-secrete", "192.168.1.67")
        self.manager.reset_password("tetrew", "valeur-secrete")
        self.monitor.check()
        self.manager.logout(session.userSessionToken)
        self.monitor.check()
        assert {type(event) for event in self.events} == {UserLoggedIn, UserLoggedOut, UserLoginPaused, UserPasswordChanged}

        with open(self.monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
            exported = [logFile.read(), str(self.monitor), self.monitor.to_json(), *[event.to_json() for event in self.events], *[str(event) for event in self.events]]
        for text in exported:
            for secret in ("valeur-secrete", "jeton-secret", "192.168.1", OTHER_PASSWORD, session.userSessionToken, session.userSessionFingerprint, "scrypt"):
                assert secret not in text, secret

    def test_security_damaged_accounts(self):
        self.monitor.check()

        with open(os.path.join(self.directory, "users", "users.sen"), "wb") as file:
            file.write(b"damaged")
        assert self.monitor.check() == self.monitor.check() == False
        assert (len(self.events), self.monitor.monitorUserCount) == (1, 2)

    def test_security_several_threads(self):
        errors = []

        def use_account(name: str, password: str):
            try:
                for number in range(5):
                    session = self.manager.login(name, password, "media")
                    assert session != False
                    assert self.manager.logout(session.userSessionToken) == True
            except Exception as error:
                errors.append(error)

        assert self.monitor.start() == True
        threads = [threading.Thread(target=use_account, args=values, daemon=True) for values in [("tetrew", PASSWORD), ("lea", OTHER_PASSWORD), ("lea", OTHER_PASSWORD)]]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert [thread for thread in threads if thread.is_alive()] == []
        assert errors == []
        assert self.monitor.stop() == True
        self.monitor.check()
        assert self.monitor.get_connected_users() == []
        assert [event for event in self.events if isinstance(event, Error)] == []
