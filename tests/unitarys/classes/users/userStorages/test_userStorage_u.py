"""extra import"""
from unittest import mock

from freezegun import freeze_time
import unittest

"""core imports"""
from classes.registries.classRegistry import ClassRegistry
from classes.users.admin import Admin
from classes.users.invited import Invited
from classes.users.userStorages.userStorage import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testUsers import *

class Test_userStorage_u(UsersTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserStorage

            heritage:
                UsersTests
                CommonClassTests_u

            test list:
                users
                sessions
                unreadable
                failed writing
                class registry
                bad creation
                lock of a session
    """

    coreClass = UserStorage

    def setUp(self):
        UsersTests.setUp(self)
        self.instance = UserStorage(readOnly=False)

    def test_users(self):
        assert (self.instance.is_ready(), self.instance.read_users()) == (True, [])
        assert self.instance.save_user(Admin(userName="tetrew")) == True
        assert self.instance.save_user(Invited(userName="lea")) == True
        assert self.instance.save_user(User(userName="LEA")) == True
        assert [(user.userName, type(user)) for user in self.instance.read_users()] == [("tetrew", Admin), ("LEA", User)]

        damagedUser = User(userName="a")
        damagedUser._id = "bad"
        for badUser in [User(), damagedUser, "lea", None]:
            assert self.instance.save_user(badUser) == False

        assert self.instance.save_session(UserSession(userSessionToken="a", userName="lea")) == True
        assert self.instance.remove_user("lea") == True
        assert (len(self.instance.read_users()), self.instance.read_sessions()) == (1, [])
        assert self.instance.remove_user("lea") == self.instance.remove_user("") == self.instance.remove_user(1) == False

    def test_sessions(self):
        with freeze_time("2026-01-01"):
            old = UserSession(userSessionToken="old", userName="a", timeToLive=60)
            assert self.instance.save_session(old) == True

        session = UserSession(userSessionToken="new", userName="a", timeToLive=60)
        assert self.instance.save_session(session) == self.instance.save_session(session) == True
        assert self.instance.read_sessions() == [session]

        damagedSession = session.clone(readOnly=False)
        damagedSession._id = "bad"
        for badSession in [UserSession(), damagedSession, None]:
            assert self.instance.save_session(badSession) == False

        assert self.instance.remove_session(session.userSessionFingerprint) == True
        assert self.instance.remove_session(session.userSessionFingerprint) == False

        # a damaged session is forgotten
        self.instance._storedData["sessions"].append({})
        assert self.instance.read_sessions() == []

    def test_unreadable(self):
        with mock.patch.object(self.instance, "read_data", return_value=None):
            assert (self.instance.read_users(), self.instance.read_sessions()) == (None, None)
            assert self.instance.save_user(User(userName="a")) == self.instance.save_session(UserSession(userSessionToken="a")) == False

    def test_failed_writing(self):
        with mock.patch.object(self.instance, "write_data", return_value=False):
            assert self.instance.save_user(User(userName="a")) == False
        assert self.instance.read_users() == []

    def test_class_registry(self):
        class Child(Invited):
            pass

        registry = ClassRegistry(readOnly=False)
        assert registry.register_class(Child) == True
        assert self.instance.set_class_registry(registry) == True
        assert self.instance.get_class_registry() is registry
        assert self.instance.save_user(Child(userName="tom")) == True
        assert self.instance.read_users()[0].userCategories == ["Child", "Invited", "User"]

        # without the mod: never more rights
        assert self.instance.set_class_registry(ClassRegistry()) == True
        assert type(self.instance.read_users()[0]) is Invited
        assert self.instance.set_class_registry("bad") == UserStorage().set_class_registry(registry) == False

    def test_bad_creation(self):
        with self.assertRaises(TypeError):
            UserStorage(id="bad")

    def test_lock_of_a_session(self):
        session = UserSession(userSessionToken="a", userName="lea", timeToLive=60)
        self.instance.save_session(UserSession(userSessionToken="b", userName="lea"))
        self.instance.save_session(session)
        assert self.instance.change_session_lock(session.userSessionFingerprint, True) == True
        assert [savedSession.userSessionIsLocked for savedSession in self.instance.read_sessions()] == [False, True]

        # the end of the session stays the same
        assert self.instance.read_sessions()[1].lastModificationDatetime == session.lastModificationDatetime
        assert self.instance.change_session_lock(session.userSessionFingerprint, False) == True
        assert self.instance.read_sessions()[1] == session
        assert self.instance.change_session_lock("unknown", True) == self.instance.change_session_lock(session.userSessionFingerprint, "bad") == False
