"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.users.admin import Admin
from classes.users.invited import Invited
from classes.users.superUser import SuperUser
from classes.users.user import User
from classes.users.userRight import *
from classes.users.userSession import UserSession
from tests.commons.commonClassTests_u import *

class Test_userRight_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserRight

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                properties
                check methods
                static checks
                shown text
                default right
                allowed right
                update
                from dict
                str
    """

    coreClass = UserRight

    def setUp(self):
        self.instance = UserRight(userRightName="playMusic", userRightText="Ecouter la musique", userRightCategories=["SuperUser"], id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.userRightName, self.instance.userRightText, self.instance.userRightCategories, self.instance.userRightIsForAdmin, self.instance.isConform) == ("playMusic", "Ecouter la musique", ["SuperUser"], False, True)
        assert (UserRight().userRightName, UserRight().userRightCategories, UserRight().isConform) == ("", [], True)

        for values in [{"userRightName": "two words"}, {"userRightName": "a\n"}, {"userRightName": "a" * 101}, {"userRightName": 1}, {"userRightText": "a\nb"}, {"userRightText": "a" * 101}, {"userRightText": 1}, {"userRightCategories": "Admin"}, {"userRightCategories": ["User", "User"]}, {"userRightCategories": [""]}, {"userRightIsForAdmin": 1}]:
            with self.assertRaises(TypeError):
                UserRight(**values)

    def test_properties(self):
        for name, value, badValue in [("userRightName", "other", "two words"), ("userRightText", "other", "a\n"), ("userRightCategories", ["Invited"], "Invited"), ("userRightIsForAdmin", True, 1)]:
            version = self.instance.instanceVersion
            setattr(self.instance, name, value)
            assert (getattr(self.instance, name), self.instance.instanceVersion) == (value, version + 1)

            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValue)
            with self.assertRaises(PermissionError):
                setattr(UserRight(), name, value)

    def test_check_methods(self):
        for name in ["userRightName", "userRightText", "userRightCategories", "userRightIsForAdmin"]:
            value = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", 1)
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert self.instance.check_attributes_conformity() == False
            setattr(self.instance, f"_{name}", value)
            assert self.instance.check_attributes_conformity() == True

        self.instance._id = "bad"
        assert (self.instance.check_attributes_conformity(), self.instance.to_dict(), str(self.instance)) == (False, {}, "class not conform")

    def test_static_checks(self):
        assert [UserRight.check_name_conformity(value) for value in ["openDoors", "a", "", "1a", "a b", None]] == [True, True, False, False, False, False]
        assert [UserRight.check_names_conformity(value) for value in [[], ["a", "b"], ["a", "a"], [1], ("a",), ["a"] * 501]] == [True, True, False, False, False, False]
        assert [UserRight.check_text_conformity(value) for value in ["", "Volets \u00e9tage", "a\tb", None]] == [True, True, False, False]

    def test_shown_text(self):
        assert self.instance.get_shown_text() == "Ecouter la musique"
        assert UserRight(userRightName="playMusic").get_shown_text() == "playMusic"

    def test_default_right(self):
        users = [User(userName="a"), Invited(userName="a"), SuperUser(userName="a"), Admin(userName="a")]
        assert [self.instance.is_default_for(user) for user in users] == [False, False, True, True]
        self.instance.userRightIsForAdmin = True
        assert [self.instance.is_default_for(user) for user in users] == [False, False, False, True]

    def test_allowed_right(self):
        for userClass in (Invited, SuperUser):
            assert self.instance.is_allowed_for(userClass(userName="a", userAllowedRights=["playMusic"])) == True
            assert self.instance.is_allowed_for(userClass(userName="a", userRefusedRights=["playMusic"])) == False
            assert self.instance.is_allowed_for(userClass(userName="a", userAllowedRights=["playMusic"], userRefusedRights=["playMusic"])) == False
            assert self.instance.is_allowed_for(userClass(userName="a", userAllowedRights=["playMusic"], isActive=False)) == False

        assert self.instance.is_allowed_for(UserSession(userName="a", userCategories=["Invited", "User"], userAllowedRights=["playMusic"])) == True
        assert self.instance.is_allowed_for(UserSession()) == False

    def test_update(self):
        assert self.instance.update({"userRightName": "a", "userRightText": "b", "userRightCategories": [], "userRightIsForAdmin": True, "unknown": 1}) == True
        assert (self.instance.userRightName, self.instance.userRightText, self.instance.userRightCategories, self.instance.userRightIsForAdmin) == ("a", "b", [], True)
        assert self.instance.update({"description": "new"}) == True
        assert self.instance.update({"unknown": 1}) == self.instance.update(1) == UserRight().update({"userRightName": "a"}) == False

    def test_from_dict(self):
        rebuilt = UserRight(readOnly=False)
        assert rebuilt.from_dict(self.instance.to_dict()) == True
        assert rebuilt.to_dict() == self.instance.to_dict()

        for badData in [1, {}, {**self.instance.to_dict(), "userRightName": 1}, {**self.instance.to_dict(), "id": "bad"}]:
            assert rebuilt.from_dict(badData) == False
            assert rebuilt.userRightName == "playMusic"
        assert UserRight().from_dict(self.instance.to_dict()) == False

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert rebuilt.from_dict(self.instance.to_dict()) == False

    def test__str__(self):
        assert "userRightName: playMusic" in str(self.instance)
