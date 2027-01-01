"""extra import"""
import unittest

"""core imports"""
from freezegun import freeze_time
from globalValues import USER_RIGHTS
from globalValues import USER_RIGHTS_FOR_ADMIN
from classes.users.admin import Admin
from classes.users.superUser import SuperUser
from classes.users.userRight import *
from classes.users.userRightManager import UserRightManager
from classes.users.userSession import UserSession

class Test_userRight_s(unittest.TestCase):
    """
        security testing class of the UserRight

            test list:
                rights of the administrators never given to one person
                disabled account and expired session
                name which can not write a false line in a log
                lists never shared
                locked right
    """

    def test_security_rights_of_the_administrators(self):
        # even if the list of the account was modified
        rights = UserRightManager.create_core_rights()
        user = SuperUser(userName="thief", userAllowedRights=list(USER_RIGHTS))

        for name in USER_RIGHTS_FOR_ADMIN:
            assert rights[name].is_allowed_for(user) == False, name

    def test_security_disabled_account_and_expired_session(self):
        for right in UserRightManager.create_core_rights().values():
            assert right.is_allowed_for(Admin(userName="a", isActive=False)) == False

        session = UserSession(userName="a", userCategories=["Admin", "SuperUser", "User"], userAllowedRights=["openDoors"], timeToLive=60)
        with freeze_time("2100-01-01"):
            for right in UserRightManager.create_core_rights().values():
                assert right.is_allowed_for(session) == False

    def test_security_false_line(self):
        for name in ["openDoors\nuser connected: tetrew", "open\r", "openDoors ", "a\x00", "../a"]:
            with self.assertRaises(TypeError):
                UserRight(userRightName=name)
            assert SuperUser(userName="a", readOnly=False).set_right(name, "allowed") == False

    def test_security_lists_never_shared(self):
        categories = ["SuperUser"]
        right = UserRight(userRightName="playMusic", userRightCategories=categories)
        categories.append("Invited")
        right.userRightCategories.append("Invited")
        assert right.userRightCategories == ["SuperUser"]

        user = SuperUser(userName="a")
        user.userAllowedRights.append("openDoors")
        assert user.userAllowedRights == []

    def test_security_locked_right(self):
        right = UserRight(userRightName="playMusic", userRightIsForAdmin=True)

        with self.assertRaises(PermissionError):
            right.userRightIsForAdmin = False
        assert right.update({"userRightIsForAdmin": False}) == right.from_dict(UserRight().to_dict()) == False
