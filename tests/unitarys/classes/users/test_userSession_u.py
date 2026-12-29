"""extra import"""
from unittest import mock

from freezegun import freeze_time
import unittest

"""core imports"""
from classes.users.userSession import *
from tests.commons.commonClassTests_u import *

class Test_userSession_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserSession

            heritage:
                CommonClassTests_u

            test list:
                creation
                properties
                check methods
                has category
                token
                update
                from dict
                clone
                str
    """

    coreClass = UserSession

    def setUp(self):
        self.instance = UserSession(userSessionToken="token", userName="tetrew", userCategories=["Admin", "SuperUser", "User"], userAddress="media:", timeToLive=60, readOnly=False)

    def test_creation(self):
        assert (self.instance.userCategory, self.instance.isConform, len(self.instance.userSessionFingerprint)) == ("Admin", True, 64)
        assert (UserSession().userSessionFingerprint, UserSession().userCategory, UserSession().userCategories, UserSession().isConform) == ("", "", [], True)

        for values in [{"userSessionToken": 1}, {"userSessionToken": "a" * 201}, {"userName": 1}, {"userCategories": "Admin"}, {"userCategories": [1]}, {"userAddress": 1}, {"userAddress": "a" * 201}]:
            with self.assertRaises(TypeError):
                UserSession(**values)

    def test_properties(self):
        for name, value, badValue in [("userSessionToken", "other", 1), ("userName", "lea", 1), ("userCategories", ["User"], [1]), ("userAddress", "a", 1)]:
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            with self.assertRaises(PermissionError):
                setattr(UserSession(), name, value)
        assert self.instance.userSessionFingerprint == UserSession.get_token_fingerprint("other")

        for name in ["userSessionFingerprint", "userCategory"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, "a")

    def test_check_methods(self):
        for name in ["userSessionToken", "userName", "userCategories", "userAddress", "userSessionFingerprint"]:
            value = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", (1,))
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            setattr(self.instance, f"_{name}", value)
        assert self.instance.check_attributes_conformity() == True

        with mock.patch.object(UserSession, "userCategory", new_callable=mock.PropertyMock, return_value=1):
            assert self.instance.check_userCategory_conformity() == False

        self.instance._userSessionFingerprint = 1
        assert (self.instance.to_dict(), str(self.instance), self.instance.clone()) == ({}, "class not conform", False)
        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_has_category(self):
        assert (self.instance.has_category("SuperUser"), self.instance.has_category("Invited")) == (True, False)

        with freeze_time("2100-01-01"):
            assert self.instance.has_category("SuperUser") == False

    def test_token(self):
        assert len({UserSession.create_session_token() for index in range(100)}) == 100
        assert UserSession.get_token_fingerprint("") == UserSession.get_token_fingerprint(None) == ""
        assert UserSession.get_token_fingerprint("\ud800") != ""

    def test_update(self):
        assert self.instance.update({"userSessionToken": "new", "userName": "lea", "userCategories": [], "userAddress": ""}) == True
        assert (self.instance.userSessionToken, self.instance.userName, self.instance.userCategory) == ("new", "lea", "")
        assert self.instance.update({"description": "new"}) == True
        assert self.instance.update({}) == self.instance.update(1) == UserSession().update({"userName": "a"}) == False

    def test_from_dict(self):
        data = self.instance.to_dict()
        same = UserSession(userSessionToken="token", readOnly=False)
        other = UserSession(userSessionToken="other", readOnly=False)
        assert same.from_dict(data) == other.from_dict(data) == True
        assert (same.userSessionToken, other.userSessionToken) == ("token", "")

        for badData in [1, {}, {**data, "userSessionFingerprint": 1}, {**data, "id": "bad"}]:
            assert same.from_dict(badData) == False
        assert UserSession().from_dict(data) == False

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert same.from_dict(data) == False

    def test_clone(self):
        assert self.instance.clone().userSessionToken == "token"

    def test__str__(self):
        assert "userName: tetrew" in str(self.instance)
