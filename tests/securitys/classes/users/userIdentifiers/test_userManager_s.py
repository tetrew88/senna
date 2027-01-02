"""extra import"""
import threading
from unittest import mock
import unittest

"""core imports"""
from classes.users.userIdentifiers import userManager as managerModule
from classes.users.userIdentifiers.userManager import *
from tests.commons.testHelpers.testUsers import *

class Test_userManager_s(UsersTests, unittest.TestCase):
    """
        security testing class of the UserManager

            heritage:
                UsersTests

            test list:
                secrets never in events and logs
                fingerprint never given
                saved token
                same work for an unknown name
                attack from the network
                memory
                logins sent together
                damaged file
                account changed during the password change
                modified list of rights never gives the rights of an administrator
                accounts saved before the rights stay readable
                locked session has no right
                unlock counts the wrong passwords
                lock never extends a session
                pin is blocked after too many errors
                pins sent together
                pin never opens a session
                pin never in events and logs
                lost password removes the pin
    """

    def setUp(self):
        UsersTests.setUp(self)
        self.manager = self.create_manager()

    def test_security_secrets_never_in_events_and_logs(self):
        session = self.manager.login("lea", OTHER_PASSWORD, "media:192.168.1.20")
        self.manager.login("lea", "wrong password")
        self.manager.login("written in the bad field", "wrong password")
        self.manager.change_password(session.userSessionToken, OTHER_PASSWORD, "new password")
        self.manager.reset_password("lea", "last password")
        self.manager.set_user_category("lea", "Admin")
        self.manager.logout(session.userSessionToken)
        passwordHash = self.manager.find_user("lea").userPasswordHash

        with open(self.manager.logFilePath, encoding="utf-8") as openedFile:
            content = openedFile.read()
        for event in self.receivedEvents:
            content += str(event) + event.to_json() + str(event.__dict__)
        content += str(self.manager) + self.manager.to_json()

        for secret in [PASSWORD, OTHER_PASSWORD, "wrong password", "written in the bad field", "new password", "last password", session.userSessionToken, session.userSessionFingerprint, passwordHash, "scrypt$", "192.168.1.20"]:
            assert secret not in content, secret
        assert len(self.receivedEvents) > 6

    def test_security_fingerprint_never_given(self):
        for user in [*self.manager.get_users(), self.manager.get_user("tetrew")]:
            assert user.userPasswordHash == ""

    def test_security_saved_token(self):
        # a stolen file of sessions does not allow to login
        session = self.manager.login("lea", OTHER_PASSWORD)
        assert session.userSessionToken not in str(self.manager._userStorage.read_data())
        assert self.manager.check_session(session.userSessionFingerprint) == False

    def test_security_same_work_for_an_unknown_name(self):
        assert self.manager.set_user_active("lea", False) == True

        with mock.patch.object(PasswordTool, "compute_password_hash", wraps=PasswordTool.compute_password_hash) as compute:
            self.manager.get_false_hash()
            counts = []

            for name in ["tetrew", "unknown", "lea"]:
                compute.reset_mock()
                assert self.manager.login(name, "wrong password") == False
                counts.append(compute.call_count)
        assert counts == [1, 1, 1]

    def test_security_attack_from_the_network(self):
        # a lot of addresses: the name is paused on the network, never on the screen of the house
        for index in range(50):
            assert self.manager.login("tetrew", "wrong password", f"address {index}") == False
        assert self.manager.get_waiting_time("tetrew", "new address") > 0
        assert self.manager.get_waiting_time("tetrew") == 0
        assert self.manager.login("tetrew", PASSWORD) != False

        # a lot of names: the address is paused
        for index in range(20):
            assert self.manager.login(f"name {index}", "wrong password", "phone") == False
        assert self.manager.get_waiting_time("lea", "phone") > 0

        for name in ["", "a\n", None]:
            assert self.manager.login(name, "wrong password", "other phone") == False

    def test_security_memory(self):
        with mock.patch.object(managerModule, "MAX_LOGIN_ERRORS_RECORDS", 10):
            for index in range(30):
                self.manager.add_login_error(f"name {index}", "")
        assert len(self.manager._loginErrors) == 10

    def test_security_logins_sent_together(self):
        results = []

        def login():
            results.append(self.manager.login("lea", "wrong password"))

        with mock.patch.object(PasswordTool, "check_password", return_value=False) as check:
            threads = [threading.Thread(target=login) for index in range(20)]

            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
        assert (results, check.call_count) == ([False] * 20, 5)

    def test_security_damaged_file(self):
        with open(self.manager._userStorage.storagePath, "wb") as openedFile:
            openedFile.write(b"damaged")

        assert (self.manager.is_available(), self.manager.has_users()) == (False, True)
        assert self.manager.create_first_administrator("thief", PASSWORD) == self.manager.create_user("thief", PASSWORD) == self.manager.login("tetrew", PASSWORD) == False

    def test_security_account_changed_during_the_password_change(self):
        token = self.manager.login("lea", OTHER_PASSWORD).userSessionToken
        method = self.manager.check_user_password

        def remove_during_check(*values):
            user = method(*values)
            assert self.manager.remove_user("lea") == True
            return user

        self.manager.check_user_password = remove_during_check
        assert self.manager.change_password(token, OTHER_PASSWORD, "new password") == False
        assert self.manager.get_user("lea") is None

    def test_security_modified_list_of_rights(self):
        user = self.manager.find_user("lea")
        user.userAllowedRights = ["manageUsers", "manageMods"]
        assert self.manager._userStorage.save_user(user) == True
        token = self.manager.login("lea", OTHER_PASSWORD).userSessionToken
        assert self.manager.check_right(token, "manageUsers") == self.manager.check_right(token, "manageMods") == False

        # a closed session has no right
        assert self.manager.is_allowed(token, "controlLights") == self.manager.logout(token) == True
        assert self.manager.is_allowed(token, "controlLights") == False

    def test_security_accounts_saved_before_the_rights(self):
        # one account which can not be read would make all of them not readable
        method = User.get_saved_data

        def get_old_data(user):
            return {key: value for key, value in method(user).items() if key not in ["userAllowedRights", "userRefusedRights"]}

        with mock.patch.object(User, "get_saved_data", get_old_data):
            assert self.manager.create_user("old", PASSWORD) == True
        other = UserManager(readOnly=False)
        assert other.open(self.create_storage()) == True
        assert (other.get_user("old").userAllowedRights, len(other.get_users())) == ([], len(self.manager.get_users()))
        assert other.login("old", PASSWORD) is not False

    def test_security_locked_session_has_no_right(self):
        session = self.manager.login("tetrew", PASSWORD)
        self.manager.lock_session(session.userSessionToken)

        for right in self.manager.get_right_manager().get_rights():
            assert self.manager.is_allowed(session.userSessionToken, right.userRightName) == False, right.userRightName

    def test_security_unlock_counts_the_wrong_passwords(self):
        token = self.manager.login("lea", OTHER_PASSWORD).userSessionToken
        self.manager.lock_session(token)

        for index in range(MAX_LOGIN_ERRORS):
            assert self.manager.unlock_session(token, "wrong password") == False

        assert self.manager.get_waiting_time("lea") > 0
        assert self.manager.unlock_session(token, OTHER_PASSWORD) == False

    def test_security_lock_never_extends_a_session(self):
        session = self.manager.login("lea", OTHER_PASSWORD)
        self.manager.lock_session(session.userSessionToken)
        assert self.manager.check_session(session.userSessionToken).lastModificationDatetime == session.lastModificationDatetime

    def open_pin_session(self):
        """
            method used for open the session of lea, who has a PIN code, then lock it

                return:
                    str (token)
        """
        token = self.manager.login("lea", OTHER_PASSWORD).userSessionToken
        assert self.manager.change_pin(token, OTHER_PASSWORD, "739164") == self.manager.lock_session(token) == True

        return token

    def test_security_pin_is_blocked_after_too_many_errors(self):
        token = self.open_pin_session()

        for index in range(MAX_PIN_ERRORS):
            assert self.manager.can_use_pin(token) == True
            assert self.manager.unlock_session_with_pin(token, "0000") == False

        # even the right code is refused now, in all the sessions, and the password is still accepted immediately
        assert self.manager.can_use_pin(token) == self.manager.unlock_session_with_pin(token, "739164") == False
        assert type(self.receivedEvents[-1]).__name__ == "UserPinBlocked"
        assert self.manager.unlock_session(token, OTHER_PASSWORD) is not False
        assert self.manager.can_use_pin(token) == True

    def test_security_pins_sent_together(self):
        token = self.open_pin_session()
        threads = [threading.Thread(target=self.manager.unlock_session_with_pin, args=(token, "0000")) for index in range(3 * MAX_PIN_ERRORS)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert self.manager._pinErrors == {"lea": MAX_PIN_ERRORS}

    def test_security_pin_never_opens_a_session(self):
        token = self.open_pin_session()
        assert self.manager.login("lea", "739164") == self.manager.unlock_session(token, "739164") == False
        assert self.manager.logout(token) == True
        assert self.manager.unlock_session_with_pin(token, "739164") == self.manager.can_use_pin(token) == False

    def test_security_pin_never_in_events_and_logs(self):
        token = self.open_pin_session()
        self.manager.unlock_session_with_pin(token, "518273")
        self.manager.unlock_session_with_pin(token, "739164")
        pinHash = self.manager.find_user("lea").userPinHash
        assert (pinHash != "", self.manager.get_user("lea").userPinHash) == (True, "")

        with open(self.manager.logFilePath, encoding="utf-8") as openedFile:
            content = openedFile.read()
        for event in self.receivedEvents:
            content += str(event) + event.to_json() + str(event.__dict__)

        for secret in ["739164", "518273", pinHash]:
            assert secret not in content + str(self.manager) + self.manager.to_json(), secret

    def test_security_lost_password_removes_the_pin(self):
        self.open_pin_session()
        assert self.manager.reset_password("lea", "last password") == True
        token = self.manager.login("lea", "last password").userSessionToken
        assert self.manager.can_use_pin(token) == False
