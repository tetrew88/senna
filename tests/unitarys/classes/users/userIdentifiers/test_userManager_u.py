"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.registries.classRegistry import ClassRegistry
from classes.users.userIdentifiers import userManager as managerModule
from classes.users.userStorages.encryptedUserStorage import EncryptedUserStorage
from classes.users.userIdentifiers.userManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_userManager_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserManager

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                attributes
                open
                users
                first administrator
                check system password
                remove user
                set user category
                set user active
                reset password
                failed writing
                login and logout
                change password
                waiting time is exact
                login pauses and sessions
                old fingerprint becomes stronger
                category of a mod
                log
                rights of a person
                failed change of the rights
                rights given back
                rights shown to the administrator
                lock and unlock
                failed unlock
                pin
    """

    coreClass = UserManager

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = self.create_manager()
        self.receivedEvents.clear()

    def test_attributes(self):
        manager = UserManager(logFilePath="a.log", readOnly=False)
        assert manager.isConform == True

        with self.assertRaises(TypeError):
            UserManager(logFilePath=1)
        with self.assertRaises(TypeError):
            manager.logFilePath = 1
        with self.assertRaises(PermissionError):
            UserManager().logFilePath = ""

        assert manager.update({"logFilePath": "b.log"}) == manager.update({"id": 2}) == True
        assert manager.update({}) == manager.update(1) == UserManager().update({"logFilePath": ""}) == False
        assert "logFilePath: b.log" in str(manager)
        other = UserManager(readOnly=False)
        assert other.from_dict(manager.to_dict()) == True

        for badData in [1, {}, {**manager.to_dict(), "id": "bad"}]:
            assert other.from_dict(badData) == False
        assert UserManager().from_dict(manager.to_dict()) == False
        with mock.patch.object(UserIdentifier, "to_dict", return_value=False):
            assert manager.to_dict() == {}
        with mock.patch.object(UserIdentifier, "from_dict", return_value=False):
            assert other.from_dict(manager.to_dict()) == False

        manager._logFilePath = 1
        assert (manager.check_logFilePath_conformity(), str(manager)) == (False, "class not conform")
        manager._id = "bad"
        assert manager.check_attributes_conformity() == False

    def test_open(self):
        assert UserManager().open(UserStorage()) == UserManager(readOnly=False).open("bad") == False
        assert UserManager(readOnly=False).open(self.create_storage(False)) == False
        assert (self.instance.is_available(), UserManager().is_available()) == (True, False)

        # without storage, nobody can become the first administrator
        closed = UserManager()
        assert (closed.has_users(), closed.get_users(), closed.get_category_class("Admin"), closed.get_categories()) == (True, None, None, ["Invited", "SuperUser", "Admin"])
        assert closed.create_user("a", PASSWORD) == closed.create_first_administrator("a", PASSWORD) == closed.login("a", PASSWORD) == False

    def test_create_computer_manager(self):
        manager = UserManager.create_computer_manager(os.path.join(self.directory, "users"))
        assert (manager.is_available(), manager.get_user("lea").userName) == (True, "lea")
        assert manager.logFilePath == os.path.join(self.directory, "users", USERS_LOG_FILE_NAME)

        # damaged accounts: nobody is accepted, and nobody can become the first administrator
        with open(os.path.join(self.directory, "users", USERS_FILE_NAME), "wb") as openedFile:
            openedFile.write(b"damaged")
        manager = UserManager.create_computer_manager(os.path.join(self.directory, "users"))
        assert (manager.is_available(), manager.has_users()) == (False, True)

    def test_users(self):
        assert self.instance.create_user("Zoe", PASSWORD, "SuperUser") == True
        assert [(user.userName, user.userCategory) for user in self.instance.get_users()] == [("lea", "Invited"), ("tetrew", "Admin"), ("Zoe", "SuperUser")]
        assert (self.instance.get_user("LEA").userName, self.instance.get_user("unknown")) == ("lea", None)
        assert self.instance.has_users() == True

        for values in [("", PASSWORD), ("a", "short"), ("a", PASSWORD, "User"), ("a", PASSWORD, None), ("Lea", PASSWORD)]:
            assert self.instance.create_user(*values) == False
        assert self.get_events_names() == ["UserRegistered"] + ["FailedRegisterUser"] * 4 + ["UserAlreadyExists"]

    def test_first_administrator(self):
        assert self.instance.create_first_administrator("a", PASSWORD) == False

    def test_waiting_time_is_exact(self):
        # with this value of the clock, the computer finds a little more than 60 seconds
        with mock.patch("classes.users.userIdentifiers.userManager.time.monotonic", return_value=32747.871107165625):
            for index in range(5):
                self.instance.login("lea", "wrong password")
            assert self.instance.get_waiting_time("lea") == 60

    def test_login_pauses_and_sessions(self):
        assert (self.instance.get_login_pauses(), self.instance.read_sessions()) == ([], [])

        for index in range(5):
            self.instance.login("LEA", "wrong password")
        pauses = self.instance.get_login_pauses()
        assert [(pause["errorCount"], pause["user"].userName) for pause in pauses] == [(5, "lea")]
        self.instance.login("tetrew", PASSWORD)
        assert [session.userName for session in self.instance.read_sessions()] == ["tetrew"]
        assert UserManager().read_sessions() is None

    def test_check_system_password(self):
        with mock.patch.object(UserTool, "check_system_password", return_value=False) as check, mock.patch.object(UserTool, "get_system_user_name", return_value="senna"):
            # an account exists: the computer is not asked
            assert self.instance.check_system_password(PASSWORD) is None
            assert check.called == False

            manager = UserManager(readOnly=False)
            assert manager.open(UserStorage()) == True
            assert [manager.check_system_password(PASSWORD) for index in range(6)] == [False] * 6
            assert (check.call_count, manager.get_waiting_time("senna")) == (5, 60)
            manager._loginErrors.clear()

            for answer in [True, None]:
                check.return_value = answer
                assert manager.check_system_password(PASSWORD) is answer

    def test_remove_user(self):
        session = self.instance.login("lea", OTHER_PASSWORD)
        self.receivedEvents.clear()
        assert self.instance.remove_user("lea") == True
        assert self.instance.remove_user("lea") == self.instance.remove_user("tetrew") == False
        assert self.instance.check_session(session.userSessionToken) == False
        assert self.get_events_names() == ["UserUnregistered", "UserNotFound", "FailedUnregisterUser"]

    def test_set_user_category(self):
        assert self.instance.set_user_category("lea", "Admin") == self.instance.set_user_category("tetrew", "SuperUser") == True

        for values in [("lea", "Invited"), ("lea", "Unknown"), ("unknown", "Admin")]:
            assert self.instance.set_user_category(*values) == False
        assert self.get_events_names() == ["UserCategoryChanged"] * 2 + ["FailedChangeUserCategory"] * 2 + ["UserNotFound"]

    def test_set_user_active(self):
        session = self.instance.login("lea", OTHER_PASSWORD)
        self.receivedEvents.clear()
        assert self.instance.set_user_active("lea", False) == True
        assert self.instance.check_session(session.userSessionToken) == self.instance.login("lea", OTHER_PASSWORD) == False
        assert self.instance.set_user_active("lea", True) == True
        assert self.instance.login("lea", OTHER_PASSWORD) != False

        for values in [("tetrew", False), ("lea", 1), ("unknown", True)]:
            assert self.instance.set_user_active(*values) == False
        assert self.get_events_names() == ["UserDisabled", "FailedLoginUser", "UserActivated", "UserLoggedIn"] + ["FailedChangeUserState"] * 2 + ["UserNotFound"]

    def test_reset_password(self):
        session = self.instance.login("lea", OTHER_PASSWORD)
        self.receivedEvents.clear()
        assert self.instance.reset_password("lea", PASSWORD) == True
        assert self.instance.check_session(session.userSessionToken) == self.instance.reset_password("lea", "short") == self.instance.reset_password("unknown", PASSWORD) == False
        assert self.instance.login("lea", PASSWORD) != False
        assert self.get_events_names() == ["UserPasswordChanged", "FailedChangeUserPassword", "UserNotFound", "UserLoggedIn"]

    def test_failed_writing(self):
        with mock.patch.object(EncryptedUserStorage, "write_data", return_value=False):
            assert self.instance.create_user("a", PASSWORD) == self.instance.remove_user("lea") == self.instance.set_user_category("lea", "Admin") == self.instance.set_user_active("lea", False) == self.instance.login("lea", OTHER_PASSWORD) == False
        assert self.get_events_names() == ["FailedRegisterUser", "FailedUnregisterUser", "FailedChangeUserCategory", "FailedChangeUserState", "FailedLoginUser"]

    def test_login_and_logout(self):
        session = self.instance.login("Tetrew", PASSWORD)
        assert (session.userName, session.userCategory, session.timeToLive) == ("tetrew", "Admin", 12 * 3600)
        assert self.instance.login("tetrew", PASSWORD, stayConnected=True).timeToLive == 30 * 24 * 3600
        assert self.instance.logout(session.userSessionToken) == True
        assert self.instance.logout(session.userSessionToken) == self.instance.logout("") == self.instance.check_session(None) == False
        assert self.get_events_names() == ["UserLoggedIn", "UserLoggedIn", "UserLoggedOut"]

        for values in [("tetrew", OTHER_PASSWORD), ("unknown", PASSWORD), (None, None), ("tetrew", PASSWORD, 1), ("tetrew", PASSWORD, "", 1)]:
            assert self.instance.login(*values) == False

    def test_change_password(self):
        token = self.instance.login("lea", OTHER_PASSWORD).userSessionToken
        otherToken = self.instance.login("lea", OTHER_PASSWORD).userSessionToken

        for values in [(token, PASSWORD, "new password"), (token, OTHER_PASSWORD, "short"), ("bad", OTHER_PASSWORD, "new password")]:
            assert self.instance.change_password(*values) == False
        assert self.instance.change_password(token, OTHER_PASSWORD, "new password") == True

        # the other sessions are closed
        assert self.instance.check_session(token) != False
        assert self.instance.check_session(otherToken) == False

    def test_old_fingerprint_becomes_stronger(self):
        user = self.instance.find_user("lea")
        user.userPasswordHash = "scrypt$3$8$1$" + "ab" * 16 + "$" + PasswordTool.compute_password_hash(OTHER_PASSWORD, b"\xab" * 16, 3, 8, 1).hex()
        assert self.instance._userStorage.save_user(user) == True
        assert self.instance.login("lea", OTHER_PASSWORD) != False
        assert self.instance.find_user("lea").userPasswordHash.startswith("scrypt$4$") == True

    def test_category_of_a_mod(self):
        class Child(managerModule.User):
            pass

        registry = ClassRegistry(readOnly=False)
        assert registry.register_class(Child) == True
        assert self.instance._userStorage.set_class_registry(registry) == True
        assert self.instance.get_categories() == ["Invited", "SuperUser", "Admin", "Child"]
        assert self.instance.set_user_category("lea", "Child") == True
        assert self.instance.get_user("lea").userCategories == ["Child", "User"]

    def test_log(self):
        def fail(event):
            raise ValueError(PASSWORD)

        path = self.instance.logFilePath
        assert os.path.isfile(path) == True
        self.instance.on_event = fail
        assert self.instance.emit_user_event("notFound") == False

        with open(path, encoding="utf-8") as openedFile:
            content = openedFile.read()
        assert "on_event failed: ValueError" in content
        assert PASSWORD not in content

        with mock.patch.object(managerModule, "MAX_LOG_SIZE", 1):
            assert self.instance.write_log("new") == True
        assert len(os.listdir(os.path.dirname(path))) == 2
        assert UserManager().write_log("a") == False
        assert UserManager().on_event(None) is None

        with mock.patch.object(FolderTool, "create_folder", return_value=False):
            assert UserManager(logFilePath=os.path.join(self.directory, "unknown", "a.log")).write_log("a") == False

    def test_rights_of_a_person(self):
        token = self.instance.login("lea", OTHER_PASSWORD).userSessionToken
        self.receivedEvents.clear()
        assert (self.instance.is_allowed(token, "openDoors"), self.instance.is_allowed(token, "controlLights")) == (False, True)
        assert self.instance.set_user_right("lea", "openDoors", "allowed") == self.instance.set_user_right("lea", "controlLights", "refused") == True

        # the session receives the change immediately
        assert (self.instance.check_right(token, "openDoors"), self.instance.check_right(token, "controlLights")) == (True, False)
        assert [(type(event).__name__, event.targetUserName, event.changedUserRightName, event.changedUserRightState) for event in self.receivedEvents] == [("UserRightsChanged", "lea", "openDoors", "allowed"), ("UserRightsChanged", "lea", "controlLights", "refused")]

        # only the differences with the category are kept
        for state in ("refused", "default"):
            assert self.instance.set_user_right("lea", "openDoors", state) == True
            assert self.instance.get_user("lea").userAllowedRights + self.instance.get_user("lea").userRefusedRights == ["controlLights"]
        assert self.instance.set_user_right("lea", "controlLights", "allowed") == True
        assert self.instance.get_user("lea").userRefusedRights == []

    def test_failed_change_of_the_rights(self):
        for values in [("unknown", "openDoors", "allowed"), ("lea", "unknownRight", "allowed"), ("lea", "openDoors", "maybe"), ("tetrew", "openDoors", "refused"), ("lea", "manageUsers", "allowed")]:
            assert self.instance.set_user_right(*values) == False
        assert [event.subEvent for event in self.receivedEvents] == ["", "right unknown", "value not conform", "an administrator has all the rights", "right reserved to the administrators"]
        assert "unknownRight" not in "".join(str(event) for event in self.receivedEvents)
        self.receivedEvents.clear()
        assert self.instance.set_user_right("lea", "openDoors", "allowed") == True

        with mock.patch.object(self.instance._userStorage, "save_user", return_value=False):
            assert self.instance.set_user_right("lea", "controlLights", "refused") == self.instance.reset_user_rights("lea") == False
        assert self.instance.reset_user_rights("unknown") == False
        assert self.get_events_names() == ["UserRightsChanged", "FailedChangeUserRights", "FailedChangeUserRights", "UserNotFound"]
        assert self.instance.get_user("lea").userAllowedRights == ["openDoors"]

    def test_rights_given_back(self):
        assert self.instance.set_user_right("lea", "openDoors", "allowed") == self.instance.set_user_right("lea", "controlLights", "refused") == True
        self.receivedEvents.clear()
        assert self.instance.reset_user_rights("lea") == True
        assert [(event.changedUserRightName, event.changedUserRightState) for event in self.receivedEvents] == [("openDoors", "default"), ("controlLights", "default")]
        assert (self.instance.get_user("lea").userAllowedRights, self.instance.get_user("lea").userRefusedRights) == ([], [])

    def test_rights_shown_to_the_administrator(self):
        names = [right.userRightName for right in self.instance.get_changeable_rights(self.instance.get_user("lea"))]
        assert ("openDoors" in names, "manageUsers" in names) == (True, False)
        assert self.instance.get_changeable_rights(self.instance.get_user("tetrew")) == []

        # a disabled account shows the rights that it will have
        assert self.instance.set_user_active("lea", False) == True
        rights = self.instance.get_user_rights(self.instance.get_user("lea"))
        assert (rights["controlLights"], rights["openDoors"]) == (True, False)

    def test_lock_and_unlock(self):
        token = self.instance.login("lea", OTHER_PASSWORD).userSessionToken
        self.receivedEvents.clear()
        assert self.instance.lock_session(token) == self.instance.lock_session(token) == True
        session = self.instance.check_session(token)
        assert (session.userSessionIsLocked, session.has_category("Invited")) == (True, False)
        assert self.instance.change_password(token, OTHER_PASSWORD, "another password") == False

        session = self.instance.unlock_session(token, OTHER_PASSWORD)
        assert (session.userSessionToken, session.userSessionIsLocked, session.has_category("Invited")) == (token, False, True)
        assert [type(event).__name__ for event in self.receivedEvents] == ["UserSessionLocked", "UserSessionUnlocked"]

        # a locked session can be closed
        self.instance.lock_session(token)
        assert self.instance.logout(token) == True

    def test_failed_unlock(self):
        token = self.instance.login("lea", OTHER_PASSWORD).userSessionToken
        self.instance.lock_session(token)
        assert self.instance.unlock_session(token, "wrong password") == self.instance.unlock_session("unknown", OTHER_PASSWORD) == self.instance.lock_session("unknown") == False
        assert self.instance.check_session(token).userSessionIsLocked == True
        self.receivedEvents.clear()

        # closed by another program during the check of the password
        with mock.patch.object(self.instance._userStorage, "change_session_lock", return_value=False):
            assert self.instance.unlock_session(token, OTHER_PASSWORD) == False
        assert [(type(event).__name__, event.subEvent) for event in self.receivedEvents] == [("FailedUnlockUserSession", "session closed")]

        other = self.instance.login("lea", OTHER_PASSWORD).userSessionToken
        with mock.patch.object(self.instance._userStorage, "change_session_lock", return_value=False):
            assert self.instance.lock_session(other) == False

    def test_pin(self):
        token = self.instance.login("lea", OTHER_PASSWORD).userSessionToken
        assert self.instance.can_use_pin(token) == self.instance.can_use_pin("bad") == self.instance.remove_pin(token) == self.instance.unlock_session_with_pin(token, "1234") == False
        assert self.instance.change_pin(token, OTHER_PASSWORD, "12") == self.instance.change_pin(token, "wrong password", "1234") == self.instance.change_pin("bad", OTHER_PASSWORD, "1234") == False
        assert self.instance.change_pin(token, OTHER_PASSWORD, "1234") == self.instance.can_use_pin(token) == True

        assert self.instance.lock_session(token) == True
        # a locked session can not change its own code
        assert self.instance.change_pin(token, OTHER_PASSWORD, "4321") == self.instance.remove_pin(token) == False
        assert self.instance.unlock_session_with_pin(token, "4321") == self.instance.unlock_session_with_pin(token, None) == False
        session = self.instance.unlock_session_with_pin(token, "1234")
        assert (session.userSessionToken, session.userSessionIsLocked, self.instance._pinErrors) == (token, False, {})
        assert self.instance.remove_pin(token) == True
        assert self.instance.can_use_pin(token) == False
        assert [type(event).__name__ for event in self.receivedEvents if "Pin" in type(event).__name__] == ["UserPinChanged", "UserPinRemoved"]

    def test_pin_not_saved(self):
        token = self.instance.login("lea", OTHER_PASSWORD).userSessionToken

        with mock.patch.object(self.instance._userStorage, "save_user", return_value=False):
            assert self.instance.change_pin(token, OTHER_PASSWORD, "1234") == False

        assert type(self.receivedEvents[-1]).__name__ == "FailedChangeUserPin"
